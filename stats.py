import csv
import matplotlib.pyplot as plt


def read_data(filename):
    hours = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        next(reader)  
        for row in reader:
            hr = row[0].strip()
            if hr != '':
                hours.append(float(hr))
    return hours


def make_histogram(ls):
    plt.hist(ls, bins=10, edgecolor='black')
    plt.title('Student Exercise Hours per Week')
    plt.xlabel('Hours of Exercise')
    plt.ylabel('Number of Students')
    plt.show()


def average(ls):
    return sum(ls) / len(ls)


def prop_above(ls):
    avg = average(ls)
    count_above = sum(1 for x in ls if x > avg)
    return count_above / len(ls)


def median(ls):
    ls_sorted = sorted(ls)
    n = len(ls_sorted)
    if n % 2 == 1:
        return ls_sorted[n // 2]
    else:
        mid1 = ls_sorted[n // 2 - 1]
        mid2 = ls_sorted[n // 2]
        return (mid1 + mid2) / 2


def main():
    filename = 'StudentExercise.csv'
    hours = read_data(filename)
    make_histogram(hours)
    print(f"Average hours: {average(hours):.2f}")
    print(f"Proportion above average: {prop_above(hours):.2f}")
    print(f"Median hours: {median(hours):.2f}")

if __name__ == "__main__":
    main()
