def countYZ(s):
	"""
	Given a string, count the number of words ending in 'y' or 'z'.
	The 'y' in "heavy" and the 'z' in "fez" count, but not the 'y' in "yellow"
	(not case sensitive). A y or z is at the end of a word if there is not
	an alphabetic letter immediately following it.
	"""
	in_word = False

	if len(s) > 0 and s[0].isalpha():
		in_word = True

	count = 0
	i = 0

	while i < len(s):
		if in_word and s[i].isalpha() and ( s[i] == 'y' or s[i] == 'Y' or s[i] == 'z' or s[i] == 'Z' ) and i + 1 < len(s) and not s[i + 1].isalpha():
			count += 1
			in_word = False

		elif in_word and s[i].isalpha() and ( s[i] == 'y' or s[i] == 'Y' or s[i] == 'z' or s[i] == 'Z' ) and i + 1 == len(s):
			count += 1

		elif in_word == False and s[i].isalpha() and i + 1 < len(s) and s[i+1].isalpha():
			in_word = True
		
		elif in_word == False and s[i].isalpha() and ( s[i] == 'y' or s[i] == 'Y' or s[i] == 'z' or s[i] == 'Z' ) and i + 1 < len(s) and not s[i+1].isalpha():
			count += 1
		
		elif in_word == False and s[i].isalpha() and ( s[i] == 'y' or s[i] == 'Y' or s[i] == 'z' or s[i] == 'Z' ) and i + 1 == len(s):
			in_word = True
			count += 1

		i += 1

	return count


def test_countYZ():

	# ========== CodingBat Explicit Test Cases ==========
	assert countYZ("fez day") == 2
	assert countYZ("day fez") == 2
	assert countYZ("day fyyz") == 2
	assert countYZ("day yak") == 1
	assert countYZ("day:yak") == 1
	assert countYZ("!!day--yaz!!") == 2
	assert countYZ("yak zak") == 0
	assert countYZ("DAY abc XYZ") == 2
	assert countYZ("aaz yyz my") == 3
	assert countYZ("y2bz") == 2
	assert countYZ("zxyx") == 0

	# ========== Single Word Tests ==========
	assert countYZ("happy") == 1
	assert countYZ("fez") == 1
	assert countYZ("buzz") == 1
	assert countYZ("dizzy") == 1
	assert countYZ("crazy") == 1
	assert countYZ("lazy") == 1
	assert countYZ("cozy") == 1
	assert countYZ("hazy") == 1

	# ========== Case Insensitivity ==========
	assert countYZ("HAPPY") == 1
	assert countYZ("FEZ") == 1
	assert countYZ("HaPpY") == 1
	assert countYZ("BuZz") == 1
	assert countYZ("CrAzY") == 1
	assert countYZ("LaZy") == 1

	# ========== y/z NOT at End (Should NOT Count) ==========
	assert countYZ("yellow") == 0
	assert countYZ("yes") == 0
	assert countYZ("you") == 0
	assert countYZ("zebra") == 0
	assert countYZ("zone") == 0
	assert countYZ("yoga") == 0
	assert countYZ("zeal") == 0
	assert countYZ("layer") == 0
	assert countYZ("raze") == 0
	assert countYZ("yell") == 0
	assert countYZ("zest") == 0

	# ========== Edge Cases: Empty & Single Characters ==========
	assert countYZ("") == 0
	assert countYZ("y") == 1
	assert countYZ("z") == 1
	assert countYZ("Y") == 1
	assert countYZ("Z") == 1
	assert countYZ("a") == 0
	assert countYZ("b") == 0

	# ========== Multiple y/z Words ==========
	assert countYZ("y z") == 2
	assert countYZ("Y Z") == 2
	assert countYZ("happy day lazy") == 3
	assert countYZ("fizz buzz fuzz") == 3
	assert countYZ("boy day fray spray") == 4
	assert countYZ("fizz jazz buzz fuzz") == 4

	# ========== Punctuation & Special Characters ==========
	assert countYZ("day,") == 1
	assert countYZ("fez.") == 1
	assert countYZ("happy!") == 1
	assert countYZ("day?") == 1
	assert countYZ("fez;") == 1
	assert countYZ("happy:") == 1
	assert countYZ("day...") == 1
	assert countYZ("fez!!!") == 1

	# ========== Numbers & Digits ==========
	assert countYZ("day123") == 1
	assert countYZ("fez456") == 1
	assert countYZ("happy2020") == 1
	assert countYZ("y2bz") == 2
	assert countYZ("day1fez2") == 2
	assert countYZ("y2z3") == 2

	# ========== Hyphens & Dashes ==========
	assert countYZ("fez!jazz") == 2
	assert countYZ("boy-girl") == 1
	assert countYZ("day--fray") == 2
	assert countYZ("happy---lazy") == 2
	assert countYZ("fez-buzz") == 2

	# ========== Complex Mixed Strings ==========
	assert countYZ("the boy is happy") == 2
	assert countYZ("buy by guy sky") == 4
	assert countYZ("cozy lazy hazy dozy") == 4
	assert countYZ("fizzy jazzy dizzy") == 3
	assert countYZ("day1fez2gay3lazy4") == 4

	# ========== No y or z ==========
	assert countYZ("hello") == 0
	assert countYZ("world") == 0
	assert countYZ("abc") == 0
	assert countYZ("computer") == 0
	assert countYZ("programming") == 0

	# ========== Only Punctuation/Spaces ==========
	assert countYZ("...") == 0
	assert countYZ("!!!") == 0
	assert countYZ("   ") == 0
	assert countYZ("---") == 0

	# ========== Consecutive y's and z's ==========
	assert countYZ("yy") == 1
	assert countYZ("zz") == 1
	assert countYZ("yyy") == 1
	assert countYZ("zzz") == 1
	assert countYZ("yyz") == 1
	assert countYZ("zzy") == 1
	assert countYZ("day fyyz") == 2

	# ========== Starting with Non-Alphabetic ==========
	assert countYZ("!happy") == 1
	assert countYZ("?day") == 1
	assert countYZ("123fez") == 1
	assert countYZ("---lazy") == 1
	assert countYZ("...y") == 1
	assert countYZ("!!!z") == 1

	# ========== Multiple Spaces & Separators ==========
	assert countYZ("day   fez") == 2
	assert countYZ("happy   lazy") == 2
	assert countYZ("boy  girl  day") == 2
	assert countYZ("day  --  fez") == 2

	# ========== Mixed Case Complex ==========
	assert countYZ("HaPpY DaY LaZy") == 3
	assert countYZ("FiZz BuZz FuZz") == 3
	assert countYZ("CRAZY HAZY LAZY") == 3

	# ========== Words Ending in Non-y/z ==========
	assert countYZ("happy dog cat bird") == 1
	assert countYZ("day hello world") == 1
	assert countYZ("apple happy day") == 2

	# ========== ADDITIONAL COMPREHENSIVE TESTS ==========

	# ========== Parentheses, Brackets, Braces ==========
	assert countYZ("day(fez)") == 2
	assert countYZ("happy[lazy]") == 2
	assert countYZ("boy{girl}day") == 2
	assert countYZ("(y)") == 1
	assert countYZ("[z]") == 1
	assert countYZ("{happy}") == 1

	# ========== Apostrophes & Contractions ==========
	assert countYZ("boy's") == 1
	assert countYZ("day's") == 1
	assert countYZ("happy's") == 1
	assert countYZ("fez'") == 1

	# ========== Underscores ==========
	assert countYZ("day_fez") == 2
	assert countYZ("happy_lazy") == 2
	assert countYZ("boy_girl_day") == 2
	assert countYZ("y_z") == 2

	# ========== Leading & Trailing Whitespace ==========
	assert countYZ(" day") == 1
	assert countYZ("fez ") == 1
	assert countYZ(" happy ") == 1
	assert countYZ("  lazy  ") == 1

	# ========== Tabs & Mixed Whitespace ==========
	assert countYZ("day\tfez") == 2
	assert countYZ("happy\tlazy") == 2
	assert countYZ("boy\t\tday") == 2

	# ========== Very Long Words Ending in y/z ==========
	assert countYZ("antidisestablishmentarianismday") == 1
	assert countYZ("pneumonoultramicroscopicsilicovolcanoconiosis") == 0
	assert countYZ("supercalifragilisticexpialidocioushappy") == 1
	assert countYZ("flibbertigibbertyweirdfilagoohappyfuzz") == 1

	# ========== Multiple y/z in Middle (Should NOT Count) ==========
	assert countYZ("yummy") == 1
	assert countYZ("fuzzy") == 1
	assert countYZ("jazzy") == 1
	assert countYZ("zippy") == 1
	assert countYZ("zyzyzy") == 1

	# ========== Alternating y and z ==========
	assert countYZ("yzyzyzy") == 1
	assert countYZ("yzyz") == 1
	assert countYZ("yzy") == 1

	# ========== Words Starting with y/z (Should NOT Count) ==========
	assert countYZ("yappy") == 1
	assert countYZ("zappy") == 1
	assert countYZ("zebra yellow") == 0
	assert countYZ("yodel zone") == 0

	# ========== Single y/z with Various Punctuation ==========
	assert countYZ("y.") == 1
	assert countYZ("z!") == 1
	assert countYZ("y?") == 1
	assert countYZ("z,") == 1
	assert countYZ("y;") == 1
	assert countYZ("z:") == 1
	assert countYZ("y-") == 1
	assert countYZ("z_") == 1
	assert countYZ("y/") == 1
	assert countYZ("z\\") == 1

	# ========== Multiple Words, All End in y/z ==========
	assert countYZ("happy day lazy fez") == 4
	assert countYZ("CRAZY HAZY JAZZY FIZZY") == 4
	assert countYZ("boy guy day fray spray") == 5

	# ========== Words with Numbers in Middle ==========
	assert countYZ("d4y") == 1
	assert countYZ("f3z") == 1
	assert countYZ("h4ppy") == 1
	assert countYZ("c0z3y") == 2

	# ========== Complex Real-World Examples ==========
	assert countYZ("I'm happy to say goodbye!") == 2
	assert countYZ("Let's enjoy the lazy hazy days.") == 3
	assert countYZ("fizzy, buzzy, and fuzzy") == 3
	assert countYZ("Day 1: buy, day 2: try") == 4
	assert countYZ("Analyze the data quickly.") == 1

	# ========== Words Starting & Ending in y/z ==========
	assert countYZ("yay") == 1
	assert countYZ("ziz") == 1
	assert countYZ("yappy day") == 2
	assert countYZ("zippy lazy") == 2

	# ========== Uncommon Separators ==========
	assert countYZ("day@fez") == 2
	assert countYZ("happy#lazy") == 2
	assert countYZ("boy$girl$day") == 2
	assert countYZ("y%z") == 2
	assert countYZ("fez&jazz") == 2
	assert countYZ("day*fez") == 2
	assert countYZ("happy+lazy") == 2

	# ========== All y's and z's ==========
	assert countYZ("yyyyy") == 1
	assert countYZ("zzzzz") == 1
	assert countYZ("yyyzzz") == 1
	assert countYZ("zzzyyy") == 1

	# ========== Single Letter at Start/End ==========
	assert countYZ("y b z") == 2
	assert countYZ("z x y") == 2
	assert countYZ("a y b z c") == 2

	# ========== Repeated Non-Alphabetic Characters ==========
	assert countYZ("day!!! fez...") == 2
	assert countYZ("happy??? lazy!!!") == 2
	assert countYZ("day,,,fez") == 2

	print("All 154 tests passed!")


if __name__ == "__main__":
	test_countYZ()

