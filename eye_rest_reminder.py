#!/usr/bin/env python3
"""
20-20-20 Eye Rest Reminder Application
=====================================
Reminds users to follow the 20-20-20 rule: every 20 minutes, look at something 
20 feet away for 20 seconds to reduce eye strain.

Features:
- Full-screen overlay that appears every 20 minutes
- 20-second countdown timer
- Manual close button for user control
- Always on top of other windows
- Auto-start with Windows
"""

import tkinter as tk
from tkinter import ttk
import threading
import time
import sys
import os
from datetime import datetime, timedelta
import winreg
import subprocess
import pystray
from PIL import Image, ImageDraw
import io
import base64

class EyeRestReminder:
    def __init__(self):
        self.root = None
        self.overlay_window = None
        self.is_break_active = False
        self.break_timer = None
        self.reminder_thread = None
        self.running = True
        self.tray_icon = None
        
        # Settings
        self.reminder_interval = 20 * 60  # 20 minutes in seconds
        self.break_duration = 20  # 20 seconds
        
        # Create system tray icon and main application
        self.setup_main_window()
        self.setup_system_tray()
        self.start_reminder_timer()
        
    def setup_main_window(self):
        """Create the main control window (hidden by default)"""
        self.root = tk.Tk()
        self.root.title("20-20-20 Eye Rest Reminder")
        self.root.geometry("450x550")  # Made taller to fit all content
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(True, True)  # Allow resizing so user can see everything
        self.root.withdraw()  # Hide main window initially
        
        # Create menu bar
        self.create_menu()
        
        # Main frame with modern styling
        main_frame = tk.Frame(self.root, bg='#1a1a2e', padx=30, pady=25)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Modern title section
        title_label = tk.Label(main_frame, 
                              text="👁️ 20-20-20 Eye Rest", 
                              font=('Segoe UI', 20, 'bold'),
                              fg='#ffffff', bg='#1a1a2e')
        title_label.pack(pady=(0, 5))
        
        subtitle_label = tk.Label(main_frame, 
                                 text="Reminder Application", 
                                 font=('Segoe UI', 12),
                                 fg='#64b5f6', bg='#1a1a2e')
        subtitle_label.pack(pady=(0, 25))
        
        # Status section with modern card-like appearance
        status_card = tk.Frame(main_frame, bg='#252545', relief='flat', bd=0)
        status_card.pack(fill=tk.X, pady=(0, 20))
        
        status_inner = tk.Frame(status_card, bg='#252545', padx=20, pady=15)
        status_inner.pack(fill=tk.X)
        
        self.status_label = tk.Label(status_inner, 
                                    text="🟢 Running...", 
                                    font=('Segoe UI', 11, 'bold'),
                                    fg='#4caf50', bg='#252545')
        self.status_label.pack()
        
        self.next_reminder_label = tk.Label(status_inner, 
                                           text="⏰ Next reminder: Loading...", 
                                           font=('Segoe UI', 10),
                                           fg='#e3f2fd', bg='#252545')
        self.next_reminder_label.pack(pady=(5, 0))
        
        # Modern button helper function
        def create_modern_button(parent, text, command, bg_color='#64b5f6', hover_color='#42a5f5', width=None):
            button = tk.Button(parent,
                             text=text,
                             font=('Segoe UI', 10, 'bold'),
                             bg=bg_color, fg='white',
                             activebackground=hover_color,
                             activeforeground='white',
                             relief='flat',
                             bd=0,
                             padx=20, pady=10,
                             cursor='hand2',
                             command=command,
                             width=width)
            
            # Hover effects
            def on_enter(e):
                button.config(bg=hover_color)
            def on_leave(e):
                button.config(bg=bg_color)
                
            button.bind("<Enter>", on_enter)
            button.bind("<Leave>", on_leave)
            
            return button
        
        # Control buttons section
        controls_frame = tk.Frame(main_frame, bg='#1a1a2e')
        controls_frame.pack(fill=tk.X, pady=(0, 20))
        
        button_row1 = tk.Frame(controls_frame, bg='#1a1a2e')
        button_row1.pack(fill=tk.X, pady=(0, 10))
        
        break_now_btn = create_modern_button(button_row1, "⚡ Take Break Now", self.trigger_break_now)
        break_now_btn.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        
        reset_btn = create_modern_button(button_row1, "🔄 Reset Timer", self.reset_timer, '#ff9800', '#f57c00')
        reset_btn.pack(side=tk.RIGHT, padx=(10, 0), fill=tk.X, expand=True)
        
        toggle_btn = create_modern_button(controls_frame, "👁️ Toggle Window", self.toggle_window, '#9c27b0', '#7b1fa2')
        toggle_btn.pack(fill=tk.X)
        
        # Settings section
        settings_card = tk.Frame(main_frame, bg='#252545', relief='flat', bd=0)
        settings_card.pack(fill=tk.X, pady=(10, 20))  # Added more top padding
        
        settings_header = tk.Frame(settings_card, bg='#252545')
        settings_header.pack(fill=tk.X, padx=20, pady=(15, 10))
        
        tk.Label(settings_header, 
                text="⚙️ Settings", 
                font=('Segoe UI', 12, 'bold'),
                fg='#ffffff', bg='#252545').pack(anchor=tk.W)
        
        settings_content = tk.Frame(settings_card, bg='#252545', padx=20, pady=15)
        settings_content.pack(fill=tk.X)
        
        # Modern checkbox
        self.auto_start_var = tk.BooleanVar()
        self.auto_start_var.set(self.is_auto_start_enabled())
        
        checkbox_frame = tk.Frame(settings_content, bg='#252545')
        checkbox_frame.pack(anchor=tk.W, pady=5)  # Added padding
        
        auto_start_cb = tk.Checkbutton(checkbox_frame, 
                                      text="🚀 Start with Windows",
                                      variable=self.auto_start_var,
                                      command=self.toggle_auto_start,
                                      font=('Segoe UI', 11),  # Made font slightly larger
                                      fg='#e3f2fd', bg='#252545',
                                      selectcolor='#1a1a2e',
                                      activebackground='#252545',
                                      activeforeground='#e3f2fd')
        auto_start_cb.pack(anchor=tk.W)
        
        # Exit button
        exit_btn = create_modern_button(main_frame, "✕ Exit Application", self.exit_application, '#f44336', '#d32f2f')
        exit_btn.pack(fill=tk.X, pady=(20, 0))  # More top padding
        
        # Update next reminder time
        self.update_next_reminder_time()
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.hide_window)
        
    def create_tray_icon(self):
        """Create a system tray icon"""
        # Create a simple eye icon
        width = 64
        height = 64
        
        # Create image
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # Draw eye shape
        # Outer eye (ellipse)
        draw.ellipse([8, 20, 56, 44], fill=(100, 181, 246, 255), outline=(33, 150, 243, 255), width=2)
        
        # Inner eye (pupil)
        draw.ellipse([24, 26, 40, 38], fill=(33, 33, 33, 255))
        
        # Eye shine
        draw.ellipse([28, 28, 32, 32], fill=(255, 255, 255, 255))
        
        return image
    
    def setup_system_tray(self):
        """Setup system tray icon with menu"""
        try:
            # Create tray icon
            icon_image = self.create_tray_icon()
            
            # Create menu items
            menu_items = [
                pystray.MenuItem("👁️ 20-20-20 Eye Rest", lambda: None, enabled=False),  # Title
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("🔍 Show Window", self.show_window_from_tray),
                pystray.MenuItem("👁️ Hide Window", self.hide_window_from_tray),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("⚡ Take Break Now", self.trigger_break_now_from_tray),
                pystray.MenuItem("🔄 Reset Timer", self.reset_timer_from_tray),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("⚙️ Settings", self.show_window_from_tray),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("✕ Exit", self.exit_from_tray)
            ]
            
            # Create tray icon
            self.tray_icon = pystray.Icon(
                "EyeRestReminder",
                icon_image,
                "20-20-20 Eye Rest Reminder\nRunning in background",
                menu=pystray.Menu(*menu_items)
            )
            
            # Start tray icon in separate thread
            tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
            tray_thread.start()
            
        except Exception as e:
            print(f"Could not create system tray icon: {e}")
            print("App will continue without system tray functionality")
    
    def show_window_from_tray(self, icon=None, item=None):
        """Show window from system tray"""
        self.root.after(0, self.show_window)
    
    def hide_window_from_tray(self, icon=None, item=None):
        """Hide window from system tray"""
        self.root.after(0, self.hide_window)
    
    def trigger_break_now_from_tray(self, icon=None, item=None):
        """Trigger break from system tray"""
        self.root.after(0, self.trigger_break_now)
    
    def reset_timer_from_tray(self, icon=None, item=None):
        """Reset timer from system tray"""
        self.root.after(0, self.reset_timer)
    
    def exit_from_tray(self, icon=None, item=None):
        """Exit application from system tray"""
        self.root.after(0, self.exit_application)
        
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Show Window", command=self.show_window)
        file_menu.add_command(label="Hide Window", command=self.hide_window)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_application)
        
        # Break menu
        break_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Break", menu=break_menu)
        break_menu.add_command(label="Take Break Now", command=self.trigger_break_now)
        break_menu.add_command(label="Reset Timer", command=self.reset_timer)
        
    def start_reminder_timer(self):
        """Start the reminder timer in a separate thread"""
        if self.reminder_thread and self.reminder_thread.is_alive():
            return
            
        self.reminder_thread = threading.Thread(target=self.reminder_loop, daemon=True)
        self.reminder_thread.start()
        
    def reminder_loop(self):
        """Main reminder loop that runs in background"""
        self.next_reminder_time = datetime.now() + timedelta(seconds=self.reminder_interval)
        
        while self.running:
            time.sleep(1)  # Check every second
            
            if not self.running:
                break
                
            current_time = datetime.now()
            if current_time >= self.next_reminder_time and not self.is_break_active:
                self.show_break_overlay()
                self.next_reminder_time = current_time + timedelta(seconds=self.reminder_interval)
                self.root.after(0, self.update_next_reminder_time)
                
    def show_break_overlay(self):
        """Show the full-screen break overlay"""
        if self.is_break_active:
            return
            
        self.is_break_active = True
        
        # Create overlay window
        self.overlay_window = tk.Toplevel(self.root)
        self.overlay_window.title("Eye Rest Break - 20-20-20 Rule")
        
        # Make it full screen and always on top
        self.overlay_window.attributes('-fullscreen', True)
        self.overlay_window.attributes('-topmost', True)
        
        # Modern gradient-like background using Canvas
        canvas = tk.Canvas(self.overlay_window, highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)
        
        # Create gradient background effect
        width = self.overlay_window.winfo_screenwidth()
        height = self.overlay_window.winfo_screenheight()
        
        # Gradient from dark blue to slightly lighter blue
        for i in range(height):
            color_intensity = int(20 + (i / height) * 15)  # From #141414 to #232323
            color = f"#{color_intensity:02x}{color_intensity + 10:02x}{color_intensity + 20:02x}"
            canvas.create_line(0, i, width, i, fill=color, width=1)
        
        # Main container frame with rounded corner effect
        main_frame = tk.Frame(canvas, bg='#1a1a2e', relief='flat', bd=0)
        main_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Add subtle shadow effect with multiple frames
        shadow_frame3 = tk.Frame(canvas, bg='#0a0a0a', relief='flat', bd=0)
        shadow_frame3.place(relx=0.5, rely=0.505, anchor='center')
        
        shadow_frame2 = tk.Frame(canvas, bg='#111111', relief='flat', bd=0)
        shadow_frame2.place(relx=0.5, rely=0.503, anchor='center')
        
        shadow_frame1 = tk.Frame(canvas, bg='#161625', relief='flat', bd=0)
        shadow_frame1.place(relx=0.5, rely=0.501, anchor='center')
        
        # Content frame with padding
        content_frame = tk.Frame(main_frame, bg='#1a1a2e', padx=80, pady=60)
        content_frame.pack()
        
        # Modern title with better typography
        title_label = tk.Label(content_frame, 
                              text="⏰ TIME FOR A BREAK", 
                              font=('Segoe UI', 52, 'bold'),
                              fg='#ffffff', bg='#1a1a2e')
        title_label.pack(pady=(0, 10))
        
        # Subtitle
        subtitle_label = tk.Label(content_frame, 
                                 text="20-20-20 Rule • Eye Rest Time", 
                                 font=('Segoe UI', 18),
                                 fg='#64b5f6', bg='#1a1a2e')
        subtitle_label.pack(pady=(0, 40))
        
        # Instructions with modern styling
        instructions = [
            "👁️  Look at something 20 feet away",
            "⏱️  Keep looking for 20 seconds", 
            "💪  This helps reduce eye strain"
        ]
        
        for instruction in instructions:
            tk.Label(content_frame, 
                    text=instruction,
                    font=('Segoe UI', 24),
                    fg='#e3f2fd', bg='#1a1a2e').pack(pady=8)
        
        # Modern countdown with circular progress effect
        countdown_frame = tk.Frame(content_frame, bg='#1a1a2e')
        countdown_frame.pack(pady=40)
        
        # Create a circular progress indicator using canvas
        countdown_canvas = tk.Canvas(countdown_frame, width=150, height=150, 
                                   bg='#1a1a2e', highlightthickness=0)
        countdown_canvas.pack()
        
        # Draw outer circle (background)
        countdown_canvas.create_oval(10, 10, 140, 140, outline='#2d2d44', width=8, fill='#252545')
        
        # Draw inner circle that will be animated
        self.progress_arc = countdown_canvas.create_arc(10, 10, 140, 140, 
                                                       start=90, extent=0, 
                                                       outline='#ff6b6b', width=8, 
                                                       style='arc')
        
        self.countdown_var = tk.StringVar()
        self.countdown_label = tk.Label(countdown_canvas,
                                       textvariable=self.countdown_var,
                                       font=('Segoe UI', 28, 'bold'),
                                       fg='#ffffff', bg='#252545')
        self.countdown_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Modern close button with hover effect
        button_frame = tk.Frame(content_frame, bg='#1a1a2e')
        button_frame.pack(pady=30)
        
        close_button = tk.Button(button_frame,
                                text="✕ Close Break",
                                font=('Segoe UI', 16, 'bold'),
                                bg='#ff6b6b', fg='white',
                                activebackground='#ff5252',
                                activeforeground='white',
                                relief='flat',
                                bd=0,
                                padx=40, pady=15,
                                cursor='hand2',
                                command=self.close_break_overlay)
        close_button.pack()
        
        # Add hover effects
        def on_enter(e):
            close_button.config(bg='#ff5252')
        def on_leave(e):
            close_button.config(bg='#ff6b6b')
            
        close_button.bind("<Enter>", on_enter)
        close_button.bind("<Leave>", on_leave)
        
        # Start countdown
        self.start_countdown()
        
        # Focus on the overlay
        self.overlay_window.focus_force()
        self.overlay_window.grab_set()
        
    def start_countdown(self):
        """Start the 20-second countdown"""
        self.remaining_time = self.break_duration
        self.update_countdown()
        
    def update_countdown(self):
        """Update the countdown display"""
        if self.remaining_time > 0 and self.is_break_active:
            self.countdown_var.set(f"{self.remaining_time}")
            
            # Update progress arc
            total_time = self.break_duration  # 20 seconds
            progress = (total_time - self.remaining_time) / total_time
            extent = int(360 * progress)
            
            # Update the arc
            countdown_canvas = self.countdown_label.master
            countdown_canvas.itemconfig(self.progress_arc, extent=-extent)
            
            self.remaining_time -= 1
            self.overlay_window.after(1000, self.update_countdown)
        elif self.is_break_active:
            self.close_break_overlay()
            
    def close_break_overlay(self):
        """Close the break overlay"""
        if self.overlay_window:
            self.overlay_window.grab_release()
            self.overlay_window.destroy()
            self.overlay_window = None
        self.is_break_active = False
        
    def trigger_break_now(self):
        """Manually trigger a break"""
        if not self.is_break_active:
            self.show_break_overlay()
            
    def reset_timer(self):
        """Reset the reminder timer"""
        self.next_reminder_time = datetime.now() + timedelta(seconds=self.reminder_interval)
        self.update_next_reminder_time()
        
    def update_next_reminder_time(self):
        """Update the next reminder time display"""
        if hasattr(self, 'next_reminder_time'):
            time_str = self.next_reminder_time.strftime("%I:%M:%S %p")
            self.next_reminder_label.config(text=f"⏰ Next reminder: {time_str}")
            
    def show_window(self):
        """Show the main window"""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
        
    def hide_window(self):
        """Hide the main window"""
        self.root.withdraw()
        
    def toggle_window(self):
        """Toggle window visibility"""
        if self.root.state() == 'withdrawn':
            self.show_window()
        else:
            self.hide_window()
            
    def is_auto_start_enabled(self):
        """Check if auto-start is enabled"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                               r"Software\Microsoft\Windows\CurrentVersion\Run",
                               0, winreg.KEY_READ)
            value, _ = winreg.QueryValueEx(key, "EyeRestReminder")
            winreg.CloseKey(key)
            return True
        except FileNotFoundError:
            return False
        except Exception:
            return False
            
    def toggle_auto_start(self):
        """Toggle auto-start with Windows"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                               r"Software\Microsoft\Windows\CurrentVersion\Run",
                               0, winreg.KEY_SET_VALUE)
            
            if self.auto_start_var.get():
                # Add to startup
                script_path = os.path.abspath(__file__)
                python_path = sys.executable
                command = f'"{python_path}" "{script_path}"'
                winreg.SetValueEx(key, "EyeRestReminder", 0, winreg.REG_SZ, command)
                print("Auto-start enabled")
            else:
                # Remove from startup
                try:
                    winreg.DeleteValue(key, "EyeRestReminder")
                    print("Auto-start disabled")
                except FileNotFoundError:
                    pass
                    
            winreg.CloseKey(key)
        except Exception as e:
            print(f"Error toggling auto-start: {e}")
            
    def exit_application(self):
        """Exit the application"""
        self.running = False
        if self.overlay_window:
            self.close_break_overlay()
        
        # Stop system tray icon
        if self.tray_icon:
            self.tray_icon.stop()
            
        self.root.quit()
        self.root.destroy()
        
    def run(self):
        """Run the application"""
        # Show the main window initially so user can see it
        self.root.after(1000, lambda: print("App started - look for eye icon in system tray"))
        self.root.after(2000, self.hide_window)  # Hide after 2 seconds instead of 1
        
        # Show system tray notification
        if self.tray_icon:
            # Add a small delay to ensure tray icon is ready
            def show_notification():
                try:
                    self.tray_icon.notify("20-20-20 Eye Rest Reminder started!\nRight-click the eye icon in system tray for options")
                except:
                    pass  # Notifications might not be supported
            
            self.root.after(3000, show_notification)
        
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.exit_application()
        finally:
            # Ensure tray icon is stopped
            if self.tray_icon:
                self.tray_icon.stop()

def main():
    """Main entry point"""
    print("Starting 20-20-20 Eye Rest Reminder...")
    print("The application will run in the background.")
    print("Right-click on the window to access controls.")
    
    app = EyeRestReminder()
    app.run()

if __name__ == "__main__":
    main()
