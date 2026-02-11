def path_to_list(path):
    with open(path,"r") as netraf:
        return [my_lis.strip().split(',') for my_lis in netraf]




