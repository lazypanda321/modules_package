import Math_utils
from Math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total
from shop_package.billing import apply_tax

add_result = Math_utils.add(4,3)
print("Sum of two number is : ",add_result)

sub_result = Math_utils.subtract(10,5)
print(f"Subtraction result is: {sub_result}")

square_result = square(4)
print(f"Square is: {square_result}")

# test capitalize_words()

capitalWords = string_utils.capitalize_words("hello rachna mishra")
print(f"Capitalized word is : {capitalWords}")

# test reverse_string()

reverse_String = string_utils.reverse_string("RachnaMishra")
print(f"Reversed String is : {reverse_String}")

# test word_count()

totalWords = string_utils.word_count("Hello Rachna Mishra, How are you?")
print(f"Total words are : {totalWords}")

# Test apply_discount()

discountedPrice = disc.apply_discount(200,70)
print(f"Discounted Price is : {discountedPrice}")

# Test flat_discount()

flatPrice = disc.flat_discount(500)
print(f"Flat price is : {flatPrice}")

# Test calculate_total()

priceList = [10,20,30,40,50,60]
totaBill = calculate_total(priceList)
print(f"Total Bill is : {totaBill}")

# test apply_tax()

taxAmount = apply_tax(500)
print(f"Tax Amount is : {taxAmount}")