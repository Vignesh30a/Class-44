ms = {1,2,3,3,4,4}
print("Set:",ms)

ms.add(5)
print("Updated:",ms)

s1=ms
s2={2,4,4,6}

print("Set 1:",s1)
print("Set 2:",s2)
print("Difference")
print("Normal:",s2.difference(s1))
print("Symmetrical:",s1.symmetric_difference(s2))