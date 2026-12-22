import os,re
n=os.listdir('/input')[0]
print(sum(map(eval,re.findall(r'took= *([\d.]+) *ms',open('/input/'+n).read()))),file=open('/output/'+n[:-2]+'out','w'))