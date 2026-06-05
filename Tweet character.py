def validate_tweet(input_text):
    if len(input_text) <= 140:
        return input_text
    else:
        return input_text[:140] + "..."

tweet = input("Enter your tweet: ")

validated_tweet = validate_tweet(tweet)

print("\nValidated tweet:")
print(validated_tweet)