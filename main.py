from utils import has_cycle
from utils import read_adj_list
import sys

def main():
    adj = read_adj_list()
    print(has_cycle(adj))

if __name__ == "__main__":
    main()