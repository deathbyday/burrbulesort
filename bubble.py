class BubbleSorter:
    def __init__(self,value):
        self.abc = value
    
    def sort(self):
            count = 0
            for i in range(len(self.abc)-1):
                 temp_count = 0
                 check_swapped = False
                 for n in range(0,len(self.abc)-i-1):
                      if self.abc[n] > self.abc[n + 1]:
                         self.abc[n], self.abc[n + 1] = self.abc[n + 1], self.abc[n] 
                         temp_count += 1
                         count += 1
                         if count == 2: pass
                         elif ( count % 2) == 0: print("After round {}:".format(int((count-1)/2)),self.abc)
                      

            
    def display(self):
        print(self.abc)


if __name__ == "__main__":
    nums = [64,34,25,12,22,11,90]
    sorter = BubbleSorter(nums)

    print("Before sorting:")
    sorter.display()

    sorter.sort()

    print("After sorting")
    sorter.display()