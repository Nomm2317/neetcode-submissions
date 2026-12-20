class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # this is going to track the non dup list
        noDup = set()
        # we are going to look at every item in the list if it is not in no dup then we assume that there is no dup so we are going to addd it into the set when there is a dip then we are not going then it will make the if statement false and go to return false
        for i in nums:
            if i in noDup:
                return True
            # this is checking that there is something in there  

        #this is assing to the list, going to add to every index in the list and is the way to track the dups  
            noDup.add(i)                
        return False