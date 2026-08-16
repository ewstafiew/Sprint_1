time_list = '1h 45m,360s,25m,30m 120s,2h 60s'
total_min = 0

for time in time_list.split(','):
    for i in time.split():
        if 'h' in  i:
            total_min += int(i.replace('h', '')) * 60
        elif 'm' in  i:
            total_min += int(i.replace('m', ''))
        else:
            total_min += int(i.replace('s', '')) // 60

print(total_min)
