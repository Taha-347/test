print ("hello world")

"""
this function validates if the three a,b,c create a valid triangle or not
"""
def triangle_validator(a, b, c):
	if (a + b) > c and (a + c) > b and (b + c) > a :			
		return True

	else:
		return False

"""
this function tests the triangle validator function
"""
def main():

	print(triangle_validator(3,4,2))
	print(triangle_validator(3,2,1))

main()
