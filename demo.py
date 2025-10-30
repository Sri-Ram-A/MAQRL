#!/usr/bin/env python3
import diambra.arena
from diambra.arena import EnvironmentSettings
import matplotlib.pyplot as plt

def main():
    settings = EnvironmentSettings()
    
    # Environment creation
    env = diambra.arena.make(
        "tektagt",
        settings,
        render_mode="rgb_array"  # Get frames as arrays
    )

    observation, info = env.reset(seed=42)

    # Setup matplotlib for real-time display
    plt.ion()  # Turn on interactive mode
    fig, ax = plt.subplots(figsize=(12, 6))
    img_display = ax.imshow(observation['frame'])
    ax.axis('off')
    plt.title('Tekken Tag Tournament - DIAMBRA Arena')
    plt.tight_layout()

    step_count = 0
    max_steps = 2000  # Run longer to see more gameplay
    
    try:
        while step_count < max_steps:
            # Random actions
            actions = env.action_space.sample()
            observation, reward, terminated, truncated, info = env.step(actions)
            step_count += 1
            
            # Update display every frame
            img_display.set_data(observation['frame'])
            fig.canvas.draw_idle()
            fig.canvas.flush_events()
            
            if step_count % 100 == 0:
                print(f"Step {step_count}: Reward = {reward:.2f}")

            if terminated or truncated:
                print(f"Episode ended at step {step_count}, resetting...")
                observation, info = env.reset()
                
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        plt.close()
        env.close()
        print("Environment closed successfully")

    return 0

if __name__ == '__main__':
    main()