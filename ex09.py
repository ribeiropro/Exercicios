def primo(n):
    primos = 0
    for a in range(1, n+1):
       if n % a == 0:
          primos += 1
    if primos == 2:
       return True

def primosAte(n):
  return [p for p in range(1, n+1) if primo(p)]

print(primosAte(4454))

