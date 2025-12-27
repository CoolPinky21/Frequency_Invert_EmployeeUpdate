# LAB1
# REMINDER: The work in this assignment must be your own original work and must be completed alone
#creates dictionary that shows how often a letter appears in a word
def frequency(txt):
    '''
        >>> frequency('mama')
        {'m': 2, 'a': 2}
        >>> answer = frequency('We ARE Penn State!!!')
        >>> answer
        {'w': 1, 'e': 4, 'a': 2, 'r': 1, 'p': 1, 'n': 2, 's': 1, 't': 2}
        >>> frequency('One who IS being Trained')
        {'o': 2, 'n': 3, 'e': 3, 'w': 1, 'h': 1, 'i': 3, 's': 1, 'b': 1, 'g': 1, 't': 1, 'r': 1, 'a': 1, 'd': 1}
    '''
    # - YOUR CODE STARTS HERE -
    letterdict = {}
    letterList = []
    for index in range(len(txt)):
        letterList += txt[index]
    for letter in letterList:
        test = letter.isalpha()
        if test == True:
            letter = letter.lower()
            if letter in letterdict:
                letterdict[letter] = letterdict[letter] + 1
            else:
                letterdict[letter] = 1
    return letterdict




#invert the keys and values of the dictionary
def invert(d):
    """
        >>> invert({'one':1, 'two':2,  'three':3, 'four':4})
        {1: 'one', 2: 'two', 3: 'three', 4: 'four'}
        >>> invert({'one':1, 'two':2, 'uno':1, 'dos':2, 'three':3})
        {3: 'three'}
        >>> invert({'123-456-78':'Sara', '987-12-585':'Alex', '258715':'sara', '00000':'Alex'}) 
        {'Sara': '123-456-78', 'sara': '258715'}
    """
    # - YOUR CODE STARTS HERE -
    newkey = []
    newvalue = []
    newd = {}
    for key in d:
        newvalue.append(key)
        newkey.append(d[key])
    for i in range(len(newkey)):
        if newkey[i] not in newd:
            newd[newkey[i]] = newvalue[i]
        else:
            newd.pop(newkey[i])
        if i == (len(newkey) - 1): #checking end value for prior repeats.
            checker = check(newkey, newd)
            if checker == True:
                newd.pop(newkey[i])
    
    return newd

def check(keylst, newd):
    key = keylst[len(keylst) - 1]
    checkKey = newd.get(key, False)
    if checkKey != False:
        for index in range(len(keylst) - 2):
            if key == keylst[index]:
                return True
    return False



#add bonus to employee salary in dictionary
def employee_update(d, bonus, year):
    """
        >>> records = {2020:{"John":["Managing Director","Full-time",65000],"Sally":["HR Director","Full-time",60000],"Max":["Sales Associate","Part-time",20000]}, 2021:{"John":["Managing Director","Full-time",70000],"Sally":["HR Director","Full-time",65000],"Max":["Sales Associate","Part-time",25000]}}
        >>> employee_update(records,7500,2022)
        {2020: {'John': ['Managing Director', 'Full-time', 65000], 'Sally': ['HR Director', 'Full-time', 60000], 'Max': ['Sales Associate', 'Part-time', 20000]}, 2021: {'John': ['Managing Director', 'Full-time', 70000], 'Sally': ['HR Director', 'Full-time', 65000], 'Max': ['Sales Associate', 'Part-time', 25000]}, 2022: {'John': ['Managing Director', 'Full-time', 77500], 'Sally': ['HR Director', 'Full-time', 72500], 'Max': ['Sales Associate', 'Part-time', 32500]}}
    """
    # - YOUR CODE STARTS HERE -
    yearLst = []
    for years in d:
        yearLst.append(years)
    nameLst = []
    for name in d[yearLst[0]]:
        nameLst.append(name)
    infoLst = []
    for name in nameLst:
        infoLst.append(d[yearLst[len(yearLst) -  1]][name])
    changeD = {}
    insideD = {}
    for i in range(len(nameLst)):
        insideD[nameLst[i]] = infoLst[i].copy()
        insideD[nameLst[i]][2] = insideD[nameLst[i]][2] + bonus
    changeD[year] = insideD
    newdict = d
    newdict[year] = changeD[year]
    return newdict



def run_tests():
    
    import doctest

    # Run start tests in all docstrings
    #doctest.testmod(verbose=True)
    
    # Run start tests per function - Uncomment the next line to run doctest by function. Replace frequency with the name of the function you want to test
    doctest.run_docstring_examples(employee_update, globals(), name='LAB1',verbose=True)   

if __name__ == "__main__":
    run_tests()

