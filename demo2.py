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
    
    try:
        while step_count < max_steps:
            actions = env.action_space.sample()
            observation, reward, terminated, truncated, info = env.step(actions)
            step_count += 1
            
            # Convert RGB to BGR and display
            frame = cv2.cvtColor(observation['frame'], cv2.COLOR_RGB2BGR)
            cv2.imshow('Tekken Tag Tournament', frame)
            
            # Press 'q' to quit, 1ms delay for smooth video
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