def prob_second_white_given_first_white(W, B):
    # W = number of white balls
    # B = number of black balls
    return (W - 1) / (W + B - 1)

# Example: 3 white, 2 black
W, B = 3, 2
prob = prob_second_white_given_first_white(W, B)
print(f"Probability = {prob:.2f}")
