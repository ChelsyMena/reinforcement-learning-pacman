#%%
import pandas as pd
import matplotlib.pyplot as plt
import scienceplots

# Enable science plot style
plt.style.use(['science', 'ieee', 'no-latex'])
plt.ioff() 

#%% 
# Define files and their learning rates
files = [
    'og_lr01_norandomness.txt',
    'og_lr03_norandomness.txt',
    'og_lr05_norandomness.txt'
]
learning_rates = [0.1, 0.3, 0.5]
colors = ['blue', 'purple', 'orange']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('og_lr_reward_comparison.png', dpi=300, bbox_inches='tight')

#%%

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Steps Taken with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Steps')
plt.legend(loc='upper right')
plt.grid(True, alpha=0.2)

plt.savefig('og_lr_steps_comparison.png', dpi=300, bbox_inches='tight')
#%% 
# Define files and their discount factors
files = [
    'og_df75_norandomness.txt',
    'og_df85_norandomness.txt',
    'og_df95_norandomness.txt'
]
learning_rates = [0.75, 0.85, 0.95]
colors = ['blue', 'purple', 'orange']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             color=color,
             label=f'Discount Factor {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Q-Learning Performance with Different Discount Factors')
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('og_df_reward_comparison.png', dpi=300, bbox_inches='tight')

#%%

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             color=color, 
             label=f'Discount Factor {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Steps Taken with Different Discount Factors')
plt.xlabel('Episode')
plt.ylabel('Steps')
plt.legend(loc='upper right')
plt.grid(True, alpha=0.2)

plt.savefig('og_df_steps_comparison.png', dpi=300, bbox_inches='tight')
# %%

# Define files and their learning rates
files = [
    'og_lr03_eps02.txt',
    'og_lr03_eps035.txt',
    'og_lr03_eps05.txt'
]
learning_rates = [0.2, 0.35, 0.5]
colors = ['blue', 'purple', 'orange']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             color=color, 
             label=f'$\epsilon$ {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('og_eps_reward_comparison.png', dpi=300, bbox_inches='tight')

#%%
plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             color=color, 
             label=f'$\epsilon$ {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=40)

# Customize the plot
#plt.title('Steps Taken with Different Discount Factors')
plt.xlabel('Episode')
plt.ylabel('Steps')
plt.legend(loc='upper right')
plt.grid(True, alpha=0.2)

plt.savefig('og_eps_steps_comparison.png', dpi=300, bbox_inches='tight')
# %%
files = [
    'results/training_metrics_1000.csv',
]

plt.figure(figsize=(6, 4))

# Plot each file
for file in files:
    print((100*df['Win'].sum()/len(df['Win'])))

    df = pd.read_csv(file)

    # Plot all points with different markers for wins/losses
    wins = df[df['Win'] == 1]
    #losses = df[df['Result'] == 'loss']
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=4)
    # plt.scatter(wins['Episode'], wins['Reward'], 
    #            color="#1abb5e", marker='o', s=40)
    #plt.scatter(losses['Episode'], losses['Steps'], 
    #           color="#b40909", marker='x', s=40)

    # plt.plot(df['Episode'], df['Reward'], 
    #          #color=color, 
    #          label=f'Rewards',
    #          alpha=0.5
    #         )
    df['SmoothRewards'] = df['Reward'].rolling(10).mean()
    plt.plot(df['Episode'], df['Reward'], 
             color="Green", 
             #label=f'Rewards',
             alpha=0.2
            )
    
    #plt.show()


# Customize the plot
#plt.title('Q-Learning Performance with Di
# fferent Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')

#plt.legend(loc='upper right')
plt.grid(True, alpha=0.4)
plt.savefig('mcts-reward.png', dpi=300, bbox_inches='tight')
# %%

# Load CSV
df = pd.read_csv('training_metrics_05.csv')

# Apply smoothing (rolling average over 20 episodes)
window = 20
df['SmoothReward'] = df['AvgReward'].rolling(window).mean()
df['SmoothWinRate'] = df['WinRate'].rolling(window).mean()
df['SmoothSteps'] = df['AvgSteps'].rolling(window).mean()

# Normalize reward per step (optional)
df['RewardPerStep'] = df['AvgReward'] / (df['AvgSteps'] + 1e-5)
df['SmoothRewardNorm'] = df['RewardPerStep'].rolling(window).mean()

# Plot
plt.figure(figsize=(10,6))

plt.plot(df['Episode'], df['SmoothRewardNorm'], color='gray', linewidth=2, label='Normalized Reward (smoothed)')
plt.plot(df['Episode'], df['SmoothWinRate'], color='red', linestyle='--', linewidth=2, label='Win Rate (smoothed)')
plt.plot(df['Episode'], df['SmoothSteps'], color='blue', linestyle=':', linewidth=2, label='Avg Steps (smoothed)')

plt.xlabel('Episode')
plt.ylabel('Metric Value')
plt.title('Pacman MCTS Training Performance (Smoothed)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# %%
files = [
    'results/training_log_eps02_lr50runs_01.txt',
    'results/training_log_eps02_lr50runs_03.txt',
    'results/training_log_eps02_lr50runs_05.txt',
    'results/training_log_eps02_lr50runs_07.txt',
]
learning_rates = [0.1, 0.3, 0.5, 0.7]
colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('ext_lr_reward_comparison.png', dpi=300, bbox_inches='tight')

# %%
files = [
    'results/training_log_eps02_lr50runs_01.txt',
    'results/training_log_eps02_lr50runs_03.txt',
    'results/training_log_eps02_lr50runs_05.txt',
    'results/training_log_eps02_lr50runs_07.txt',
]
learning_rates = [0.1, 0.3, 0.5, 0.7]
colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Steps')
plt.legend(loc='upper left')
plt.grid(True, alpha=0.2)

plt.savefig('ext_lr_steps_comparison.png', dpi=300, bbox_inches='tight')

# %%

files = [
    'results/training_log_base_lr01.txt',
    'results/training_log_base_lr03.txt',
    'results/training_log_base_lr05.txt',
    'results/training_log_base_lr07.txt',
]
learning_rates = [0.1, 0.3, 0.5, 0.7]
colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.legend(loc='lower left')
plt.grid(True, alpha=0.2)

plt.savefig('extbase_lr_reward_comparison.png', dpi=300, bbox_inches='tight')

# %%
files = [
    'results/training_log_base_lr01.txt',
    'results/training_log_base_lr03.txt',
    'results/training_log_base_lr05.txt',
    'results/training_log_base_lr07.txt',
]
learning_rates = [0.1, 0.3, 0.5, 0.7]
colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file, lr, color in zip(files, learning_rates, colors):
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             color=color, 
             label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Steps')
plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('extbase_lr_steps_comparison.png', dpi=300, bbox_inches='tight')
# %%

#print wins by learning rate
files = [
    'results/training_log_eps02_lr50runs_01.txt',
    'results/training_log_eps02_lr50runs_03.txt',
    'results/training_log_eps02_lr50runs_05.txt',
    'results/training_log_eps02_lr50runs_07.txt',
]

learning_rates = [0.1, 0.3, 0.5, 0.7]
for file, lr in zip(files, learning_rates):
    df = pd.read_csv(file)
    wins = df[df['Result'] == 'win']
    print(f'Learning Rate {lr}: {len(wins)} wins out of {len(df)} episodes ({len(wins)/len(df)*100:.2f}%)')


# %%
# %%
files = [
    'results/training_log_eps02decaylr03.txt',
]
learning_rates = [0.3]
#colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file in files:
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Steps'], 
             #color=color, 
             #label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Steps'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Steps'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Steps')
#plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('extdecay_lr_steps_comparison.png', dpi=300, bbox_inches='tight')
# %%

files = [
    'results/training_log_eps02decaylr03.txt',
]
learning_rates = [0.3]
#colors = ['blue', 'purple', 'orange', 'green']

plt.figure(figsize=(6, 4))

# Plot each file
for file in files:
    # Read the data
    df = pd.read_csv(file)
    
    # Plot all points with different markers for wins/losses
    wins = df[df['Result'] == 'win']
    losses = df[df['Result'] == 'loss']
    
    # Plot lines connecting all points
    plt.plot(df['Episode'], df['Reward'], 
             #color=color, 
             #label=f'Learning Rate {lr}',
             alpha=0.5)
    
    # Plot the points
    plt.scatter(wins['Episode'], wins['Reward'], 
               color="#1abb5e", marker='o', s=20)
    plt.scatter(losses['Episode'], losses['Reward'], 
               color="#b40909", marker='x', s=10)

# Customize the plot
#plt.title('Q-Learning Performance with Different Learning Rates')
plt.xlabel('Episode')
plt.ylabel('Reward')
#plt.legend(loc='lower right')
plt.grid(True, alpha=0.2)

plt.savefig('extdecay_lr_reward_comparison.png', dpi=300, bbox_inches='tight')

# %%
