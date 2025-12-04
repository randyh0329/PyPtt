#!/usr/bin/env python3
"""
Debug script to check what data get_post() returns
"""

import PyPtt

def main():
    PTT2_ID = 'your_ptt2_id'
    PTT2_PASSWORD = 'your_ptt2_password'
    
    ptt_bot = PyPtt.API(host=PyPtt.HOST.PTT2)
    
    try:
        ptt_bot.login(ptt_id=PTT2_ID, ptt_pw=PTT2_PASSWORD, kick_other_session=True)
        print("Logged in successfully\n")
        
        # Get a post with query=False (full content)
        print("Getting post with query=False...")
        post = ptt_bot.get_post('WhoAmI', index=1, query=False)
        
        print("\n=== Post Fields ===")
        for field in PyPtt.PostField:
            value = post.get(field, None)
            if value is not None:
                # Truncate long values for display
                if isinstance(value, str) and len(value) > 100:
                    display_value = value[:100] + "..."
                elif isinstance(value, list):
                    display_value = f"[List with {len(value)} items]"
                else:
                    display_value = value
                print(f"{field}: {display_value}")
            else:
                print(f"{field}: <None>")
        
        print("\n=== Checking specific fields ===")
        print(f"Title: {post.get(PyPtt.PostField.title, 'EMPTY')}")
        print(f"Author: {post.get(PyPtt.PostField.author, 'EMPTY')}")
        print(f"Date: {post.get(PyPtt.PostField.date, 'EMPTY')}")
        print(f"Content length: {len(post.get(PyPtt.PostField.content, ''))}")
        print(f"Content preview: {post.get(PyPtt.PostField.content, 'EMPTY')[:200]}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            ptt_bot.logout()
        except:
            pass

if __name__ == '__main__':
    main()
