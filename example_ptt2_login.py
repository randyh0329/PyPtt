#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example script for connecting to PTT2 (ptt2.cc)

PTT2 (批踢踢兔) is a BBS service that focuses on personal boards and group boards.
Website: https://pttpedia.fandom.com/zh/wiki/PTT2
"""

import PyPtt
from PyPtt import export_util

def main():
    # Create API instance for PTT2
    # Use PyPtt.HOST.PTT2 to connect to ptt2.cc instead of ptt.cc
    ptt_bot = PyPtt.API(host=PyPtt.HOST.PTT2)
    target_board = 'Ptt2Law'
    
    try:
        # Login to PTT2
        # Replace with your actual PTT2 credentials
        ptt_bot.login(
            ptt_id='your_ptt2_id',
            ptt_pw='your_ptt2_password',
            kick_other_session=True  # Kick other sessions if already logged in
        )
        
        print("Successfully logged in to PTT2!")
        
        # Example: Get board information
        # PTT2 has different boards than PTT1
        # Some popular PTT2 boards: Ptt2Law, Amginevar, etc.
        board_info = ptt_bot.get_board_info(target_board)
        print(f"Board: {board_info[PyPtt.BoardField.board]}")
        print(f"Moderators: {board_info[PyPtt.BoardField.moderators]}")
        
        # Example: Get newest post index
        newest_index = ptt_bot.get_newest_index(PyPtt.NewIndex.BOARD, board=target_board)
        print(f"Newest post index: {newest_index}")
        
        # Example: Get post list
        if newest_index > 0:
            # Get last 10 posts using limit and offset
            post_list = ptt_bot.get_post_list(
                board=target_board,
                limit=10,
                offset=max(0, newest_index - 10)
            )
            print(f"\nFound {len(post_list)} posts:")
            for post in post_list:
                print(f"  [{post[PyPtt.PostField.index]}] {post[PyPtt.PostField.title]} by {post[PyPtt.PostField.author]}")
                
                # Fetch full post content
                try:
                    full_post = ptt_bot.get_post(
                        board=target_board, 
                        index=post[PyPtt.PostField.index]
                    )
                    print(f" [{full_post.get(PyPtt.PostField.content, '')[:20]}...]")
                    
                    # Export to Markdown
                    filename = f"{full_post[PyPtt.PostField.aid]}.md"
                    print(f"Exporting to Markdown: {filename}")
                    export_util.export_post_to_markdown(full_post, filename)
                except Exception as e:
                    print(f"Failed to get post content: {e}")
        
    except PyPtt.exceptions.LoginError:
        print("Login failed! Please check your credentials.")
    except PyPtt.exceptions.NoSuchBoard:
        print("Board not found on PTT2.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # Always logout when done
        try:
            ptt_bot.logout()
            print("\nLogged out from PTT2.")
        except:
            pass

if __name__ == '__main__':
    main()
