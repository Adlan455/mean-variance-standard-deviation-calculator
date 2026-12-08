import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    array1 = np.array(list).reshape(3,3)
    flattened = np.array(list)




    calculations = {
        'mean' : [array1.mean(axis=0).tolist(),array1.mean(axis=1).tolist(),flattened.mean().item()],
        'variance': [array1.var(axis=0).tolist() ,array1.var(axis=1).tolist(), flattened.var().item()],
        'standard deviation': [array1.std(axis=0).tolist() , array1.std(axis=1).tolist(), flattened.std().item()],
        'max': [array1.max(axis=0).tolist() , array1.max(axis=1).tolist(), flattened.max().item()],
        'min': [array1.min(axis=0).tolist() , array1.min(axis=1).tolist(), flattened.min().item()],
        'sum': [array1.sum(axis=0).tolist() , array1.sum(axis=1).tolist(), flattened.sum().item()],
    }



    return calculations


if __name__ == "__main__":
    a = calculate([9,1,5,3,3,3,2,9,0])
    print(a)