from animal import Cat, Dog, introduce

def main():
  kucing = Cat("Milo")
  anjing = Dog("Moli")
  
  introduce(kucing)
  introduce(anjing)

if __name__ == "__main__":
  main()