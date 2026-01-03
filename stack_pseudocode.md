Class Node:
Data
Next

Class Stack:
    Top

    Function is_empty():      # dependent on Stack
        Return True if Top is None else False

    Function push(Data):      # dependent on Stack
        NewNode = Node(Data)
        NewNode.Next = Top
        Top = NewNode

    Function pop():           # dependent on Stack
        If is_empty() is True:
            Raise Exception "Stack is empty"
        PoppedValue = Top.Data
        Top = Top.Next
        Return PoppedValue
