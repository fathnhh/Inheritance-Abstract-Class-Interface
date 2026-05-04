from reward import proccess_user_reward, QuizReward, CodingChallengeReward 

def main():
  kuis_harian = QuizReward()
  tantangan_ai = CodingChallengeReward()
  
  print("Hasil Kuis Harian:")
  proccess_user_reward(kuis_harian, 100, 0.8)
  
  print("Hasil Tantangan Coding")
  proccess_user_reward(tantangan_ai, 100, 0.8)
  
if __name__ == "__main__":
  main()