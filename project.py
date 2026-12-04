from core import *
TITLE='Real-time industrial equipment predictive maintenance device'



def demo(root):
    out=firmware(root,'sensor'); out['analytics']=anomaly([40,41,39,42,82]); assert out['hot_alarm']==1 and out['normal_alarm']==0 and out['analytics']['alert']; return out
