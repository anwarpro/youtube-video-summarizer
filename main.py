from flow import create_youtube_summary_flow, create_qa_flow
import sys
import os

def main():
    """Main function for YouTube Video Summarizer."""
    
    print("🚀 Welcome to YouTube Video Summarizer for Kids! 🚀")
    print("=" * 50)
    print()
    
    # Initialize shared store
    shared = {
        "youtube_url": None,
        "transcript": None,
        "video_title": None,
        "video_metadata": None,
        "simplified_content": None,
        "html_filename": None,
        "html_content": None
    }
    
    try:
        # Create and run the YouTube summary flow
        youtube_flow = create_youtube_summary_flow()
        youtube_flow.run(shared)
        
        # Check if the process completed successfully
        if shared.get("html_filename"):
            print()
            print("🎉 SUCCESS! 🎉")
            print("=" * 30)
            print(f"📁 Summary saved as: {shared['html_filename']}")
            print(f"📺 Video: {shared.get('video_title', 'Unknown')}")
            
            # Try to open the HTML file automatically
            try:
                import webbrowser
                file_path = os.path.abspath(shared["html_filename"])
                webbrowser.open(f"file://{file_path}")
                print(f"🌐 Opening summary in your browser...")
            except:
                print(f"💡 Manually open {shared['html_filename']} in your browser to see the summary!")
            
            print()
            print("✨ Features of your summary:")
            print("   🎨 Beautiful, colorful design")
            print("   📚 Kid-friendly explanations")
            print("   ❓ Fun questions and answers")
            print("   🎮 Interactive elements")
            print("   📱 Mobile-friendly layout")
            
        else:
            print("❌ Process did not complete successfully.")
            
    except KeyboardInterrupt:
        print("\n\n👋 Process cancelled by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Please try again or contact support if the issue persists.")

def legacy_qa_demo():
    """Legacy QA demo for testing purposes."""
    print("🔄 Running legacy QA demo...")
    
    shared = {
        "question": "In one sentence, what's the end of universe?",
        "answer": None
    }

    qa_flow = create_qa_flow()
    qa_flow.run(shared)
    print("Question:", shared["question"])
    print("Answer:", shared["answer"])

if __name__ == "__main__":
    # Check if user wants to run legacy QA demo
    if len(sys.argv) > 1 and sys.argv[1] == "--qa-demo":
        legacy_qa_demo()
    else:
        main()
