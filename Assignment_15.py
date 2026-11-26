import gc
import time
import tracemalloc

# Start memory tracking
tracemalloc.start()

# Display garbage collection status
print("GC Status:", gc.isenabled())
print("Initial GC Count:", gc.get_count())


# Function to generate objects and circular references
def generate_objects():
    data = []

    for j in range(10000):
        x = []
        y = []
        x.append(y)
        y.append(x)

        data.append(x)
        data.append(y)

    return data


# Generate objects
print("\nGenerating objects...")
result = generate_objects()

print("Objects generated successfully.")
print("Current GC Count:", gc.get_count())


# Delete references
print("\nRemoving object references...")
del result


# Check memory before garbage collection
memory_used, memory_peak = tracemalloc.get_traced_memory()

print("\nMemory Before Garbage Collection:")
print("Used Memory:", memory_used / 1024, "KB")
print("Peak Memory:", memory_peak / 1024, "KB")


# Perform manual garbage collection
begin_time = time.time()

total_collected = gc.collect()

finish_time = time.time()


# Check memory after garbage collection
memory_after, peak_after = tracemalloc.get_traced_memory()

print("\nGarbage Collection Completed")
print("Total Collected Objects:", total_collected)

print("\nMemory After Garbage Collection:")
print("Used Memory:", memory_after / 1024, "KB")
print("Peak Memory:", peak_after / 1024, "KB")

print("\nGC Execution Time:",
      (finish_time - begin_time) * 1000, "milliseconds")


# Stop memory tracking
tracemalloc.stop()

print("\nExecution completed successfully.")
