#!/usr/bin/env python3
"""
Main entry point for the LinkedIn Job Searcher application.
"""

import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

def main():
    """Main function with options to run different interfaces"""
    
    print("🤖 LinkedIn Job Searcher")
    print("=" * 40)
    print("Choose an interface:")
    print("1. Gradio Web Interface (Recommended)")
    print("2. Command Line Interface")
    print("3. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            print("\n🚀 Launching Gradio web interface...")
            try:
                from gradio_app import main as gradio_main
                gradio_main()
            except ImportError as e:
                print(f"❌ Error importing Gradio app: {e}")
                print("Make sure you have installed all dependencies: pip install -r requirements.txt")
            except Exception as e:
                print(f"❌ Error launching Gradio app: {e}")
            break
            
        elif choice == "2":
            print("\n🔧 Command line interface not implemented yet.")
            print("Please use the Gradio web interface (option 1) for now.")
            continue
            
        elif choice == "3":
            print("\n👋 Goodbye!")
            sys.exit(0)
            
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
