#!/usr/bin/env python3
"""
Test version of 20-20-20 Eye Rest Reminder
This version immediately shows the break overlay for testing purposes
"""

import tkinter as tk
from tkinter import ttk
import threading
import time

class EyeRestReminderTest:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("20-20-20 Test")
        self.root.geometry("400x300")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(False, False)
        
        # Modern test window
        main_frame = tk.Frame(self.root, bg='#1a1a2e', padx=30, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title with modern styling
        title_label = tk.Label(main_frame, 
                              text="👁️ 20-20-20 Eye Rest", 
                              font=('Segoe UI', 18, 'bold'),
                              fg='#ffffff', bg='#1a1a2e')
        title_label.pack(pady=(0, 5))
        
        subtitle_label = tk.Label(main_frame, 
                                 text="Test Application", 
                                 font=('Segoe UI', 12),
                                 fg='#64b5f6', bg='#1a1a2e')
        subtitle_label.pack(pady=(0, 30))
        
        # Modern buttons with styling
        def create_modern_button(parent, text, command, bg_color='#64b5f6', hover_color='#42a5f5'):
            button = tk.Button(parent,
                             text=text,
                             font=('Segoe UI', 11, 'bold'),
                             bg=bg_color, fg='white',
                             activebackground=hover_color,
                             activeforeground='white',
                             relief='flat',
                             bd=0,
                             padx=30, pady=12,
                             cursor='hand2',
                             command=command)
            
            # Hover effects
            def on_enter(e):
                button.config(bg=hover_color)
            def on_leave(e):
                button.config(bg=bg_color)
                
            button.bind("<Enter>", on_enter)
            button.bind("<Leave>", on_leave)
            
            return button
        
        # Test button
        test_btn = create_modern_button(main_frame, "⚡ Test Break Overlay", self.show_test_overlay)
        test_btn.pack(pady=15)
        
        # Exit button
        exit_btn = create_modern_button(main_frame, "✕ Exit", self.exit_app, '#ff6b6b', '#ff5252')
        exit_btn.pack(pady=10)
        
        # Info text
        info_label = tk.Label(main_frame, 
                             text="Click 'Test Break Overlay' to see a 5-second\ndemonstration of how the break screen looks.", 
                             font=('Segoe UI', 9),
                             fg='#b0bec5', bg='#1a1a2e',
                             justify=tk.CENTER)
        info_label.pack(pady=(20, 0))
        
        self.overlay_window = None
        self.remaining_time = 5  # 5 seconds for testing
        
    def show_test_overlay(self):
        """Show the test break overlay"""
        if self.overlay_window:
            return
            
        # Create overlay window
        self.overlay_window = tk.Toplevel(self.root)
        self.overlay_window.title("Eye Rest Break - TEST MODE")
        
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
                                 text="20-20-20 Rule • Test Mode", 
                                 font=('Segoe UI', 18),
                                 fg='#64b5f6', bg='#1a1a2e')
        subtitle_label.pack(pady=(0, 40))
        
        # Instructions with modern styling
        instructions = [
            "👁️  Look at something 20 feet away",
            "⏱️  Keep looking for 20 seconds", 
            "💪  This helps reduce eye strain",
            "",
            "⚡ This is a 5-second test"
        ]
        
        for i, instruction in enumerate(instructions):
            color = '#e3f2fd' if instruction else '#1a1a2e'
            font_size = 24 if instruction else 12
            tk.Label(content_frame, 
                    text=instruction,
                    font=('Segoe UI', font_size),
                    fg=color, bg='#1a1a2e').pack(pady=8)
        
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
                                command=self.close_overlay)
        close_button.pack()
        
        # Add hover effects
        def on_enter(e):
            close_button.config(bg='#ff5252')
        def on_leave(e):
            close_button.config(bg='#ff6b6b')
            
        close_button.bind("<Enter>", on_enter)
        close_button.bind("<Leave>", on_leave)
        
        # Start countdown
        self.remaining_time = 5  # 5 seconds for testing
        self.update_countdown()
        
        # Focus on the overlay
        self.overlay_window.focus_force()
        self.overlay_window.grab_set()
        
    def update_countdown(self):
        """Update the countdown display"""
        if self.remaining_time > 0 and self.overlay_window:
            self.countdown_var.set(f"{self.remaining_time}")
            
            # Update progress arc
            total_time = 5  # 5 seconds for test
            progress = (total_time - self.remaining_time) / total_time
            extent = int(360 * progress)
            
            # Update the arc
            countdown_canvas = self.countdown_label.master
            countdown_canvas.itemconfig(self.progress_arc, extent=-extent)
            
            self.remaining_time -= 1
            self.overlay_window.after(1000, self.update_countdown)
        elif self.overlay_window:
            self.close_overlay()
            
    def close_overlay(self):
        """Close the break overlay"""
        if self.overlay_window:
            self.overlay_window.grab_release()
            self.overlay_window.destroy()
            self.overlay_window = None
            
    def exit_app(self):
        """Exit the test application"""
        if self.overlay_window:
            self.close_overlay()
        self.root.quit()
        self.root.destroy()
        
    def run(self):
        """Run the test application"""
        self.root.mainloop()

if __name__ == "__main__":
    print("Starting 20-20-20 Test Application...")
    app = EyeRestReminderTest()
    app.run()
