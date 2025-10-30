#!/usr/bin/env python3
import diambra.arena
from diambra.arena import EnvironmentSettings
import cv2

def main():
    settings = EnvironmentSettings()
    
    env = diambra.arena.make(
        "tektagt",
        settings,
        render_mode="rgb_array"
    )

    observation, info = env.reset(seed=42)
    
    step_count = 0
    max_steps = 2000
    
    # Create named window that can be resized
    window_name = 'Tekken Tag Tournament'
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)  # Allows manual resizing
    cv2.resizeWindow(window_name, 1280, 720)  # Set initial size
    
    # Optional: Make it fullscreen
    # cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    
    try:
        while step_count < max_steps:
            actions = env.action_space.sample()
            observation, reward, terminated, truncated, info = env.step(actions)
            step_count += 1
            
            frame = cv2.cvtColor(observation['frame'], cv2.COLOR_RGB2BGR)
            
            cv2.imshow(window_name, frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            
            if step_count % 100 == 0:
                print(f"Step {step_count}: Reward = {reward:.2f}")

            if terminated or truncated:
                print(f"Episode ended, resetting...")
                observation, info = env.reset()
                
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        cv2.destroyAllWindows()
        env.close()

    return 0

if __name__ == '__main__':
    main()