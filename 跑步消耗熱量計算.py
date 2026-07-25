weight=float(input('請輸入體重:'))
run=int(input('請輸入跑步分鐘數:'))
runx=run/60
cal=weight*runx*8
print('你跑步{0}分鐘\n消耗約{1}卡'.format(run,cal))