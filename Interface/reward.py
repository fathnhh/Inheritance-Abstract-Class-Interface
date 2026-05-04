from abc import ABC, abstractmethod

class RewardSystem(ABC):
  @abstractmethod
  def calculate_score(self, base_score, accuracy):
    pass
  
  @abstractmethod
  def badge(self):
    pass

class QuizReward(RewardSystem):
  def calculate_score(self, base_score, accuracy):
    return base_score * accuracy
  
  def badge(self):
    return "Quiz Master Badge"

class CodingChallengeReward(RewardSystem):
  def calculate_score(self, base_score, accuracy):
    bonus_multiplier = 1.5
    return (base_score * accuracy) * bonus_multiplier
  
  def badge(self):
    return "Python Hacker Badge"

def proccess_user_reward(reward_system: RewardSystem, base_score, accuracy):
  final_score = reward_system.calculate_score(base_score, accuracy)
  badge = reward_system.badge()
  
  print(f"Skor Akhir: {final_score} | Badge diraih: {badge}")
