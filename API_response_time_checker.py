response_times = []
for i  in range(1,6):
    time_ms = float(input(f"Enter API response time {i}(in ms):"))
    response_times.append(time_ms)

average_time = sum(response_times) / len(response_times)
fastest_time = min(response_times)
slowest_time = max(response_times)

print(f"\nAverage response time: {average_time: .2f} ms")
print(f"fastest_time: {fastest_time} ms")
print(f"slowest_time: {slowest_time} ms")