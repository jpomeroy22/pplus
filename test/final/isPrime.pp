def isPrime(n) {
  if (n < 2 or n % 1 != 0) {
    return "error";
  }
  let i = 2;
  while (i * i <= n) {
    if (n % i == 0) {
      return false;
    }
    i = i + 1;
  }
  return true;
}

print isPrime(2);
print isPrime(1021);
print isPrime(1023);
print isPrime(9);
print isPrime(3.14);
print isPrime(0);
print isPrime(-3);

print isPrime("42");