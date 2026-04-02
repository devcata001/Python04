# #initializing the stack
# stack=[]

# #pushing to the stack
# stack.append("electronics")
# stack.append("female wears")
# stack.append("babies clothing")
# stack.append("male wears")
# stack.append("gadgets")

# print("poped page>>>:",stack.pop())
# print("poped page>>>:",stack.pop())
# print("poped page>>>:",stack.pop())
# print("poped page>>>:",stack.pop())
# print("poped page>>>:",stack.pop())
# print(stack)


from collections import deque
item_queue = deque()

#'Enqueue' - Adding orders to the back of the line
item_queue.append("order #1: Rice")
item_queue.append("order #2: Amala")
item_queue.append("order #3: Eba")

print(f"Current Queue: {list(item_queue)}")


#'Dequeue' - Processing the first order in line (FIFO)
first_item = item_queue.popleft()
print(f"Processing: {first_item}")
print(f"Remaining: {list(item_queue)}")

