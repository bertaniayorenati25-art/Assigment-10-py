def convert_minutes(number_of_episodes,duration_per_episode):
    total_minutes = number_of_episodes * duration_per_episode
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60
    return hours, remaining_minutes

number_of_episodes = int (input("Enter number of episodes: "))
duration_per_episode = int (input("Enter duration per episode(minutes): "))

hours, remaining_minutes = convert_minutes (
    number_of_episodes,
    duration_per_episode
)

print(f"\nTotal watching time: {hours} hours {remaining_minutes} minutes")