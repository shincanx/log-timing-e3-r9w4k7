import re,glob
p,=glob.glob('/input/*')
open(f'/output/{p[7:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read())))))