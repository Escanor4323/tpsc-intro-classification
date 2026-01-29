import csv
import sys
from section_b import predict_nationality

def do_stats(f):
    t = 0
    c = 0
    tp = 0
    fp = 0
    fn = 0
    
    r = csv.reader(open(f, 'r', encoding='utf-8'))
    for l in r:
        if not l: continue
        n = l[0]
        real = l[1]
        p = predict_nationality(n)
        
        t += 1
        if p == real:
            c += 1
            
        if p == 'Japanese' and real == 'Japanese':
            tp += 1
        if p == 'Japanese' and real != 'Japanese':
            fp += 1
        if p != 'Japanese' and real == 'Japanese':
            fn += 1
            
    print(f)
    print("Acc: " + str(c/t))
    if tp+fp > 0:
        print("Prec: " + str(tp/(tp+fp)))
    else:
        print("Prec: 0")
        
    if tp+fn > 0:
        print("Rec: " + str(tp/(tp+fn)))
    else:
        print("Rec: 0")
    print("----------------")

if __name__ == "__main__":
    files = ['data/musician_surnames.csv', 'data/surnames-dev.csv']
    for f in files:
        do_stats(f)
