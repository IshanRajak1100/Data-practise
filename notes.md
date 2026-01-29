Day 4 Notes (NumPy essentials + vectorization)

np.random.randn(shape)

makes random numbers from normal distribution (mean 0, std 1)

np.random.seed(0)

makes the random numbers come in the same pattern every time (reproducible)

x.shape

tells shape of array (rows, columns)

x @ y

matrix multiplication / dot product (depends on shapes)

axis concept

axis = 0

work “down the rows” (column wise)

example: x.mean(axis=0) gives mean of each column (one mean per column)

axis = 1

work “across columns” (row wise)

example: x.mean(axis=1) gives mean of each row (one mean per row)

Standardization (Z-score)

feature_mean = x.mean(axis=0)

mean of each column

feature_std = x.std(axis=0)

std (spread) of each column

z = (x - feature_mean) / feature_std

subtract mean from each column and divide by std of each column

so every column becomes mean ~0 and std ~1

division part

each column gets divided by its own std using broadcasting

slicing

[:5]

first 5 elements

[:-5]

all elements except last 5

print(z.mean(axis=0)[:5])

first 5 column means (NOT “all except last 5”)

Masking

m = y > y.mean()

makes boolean array (True/False)

True means that y value is greater than average of y

selected_mean = x[m].mean(axis=0)

x[m] selects only those rows where mask is True

then mean(axis=0) gives mean of each column of selected rows

masking meaning

make a condition mask, then use it to filter data

empty_like

anew = np.empty_like(a)

makes new array with same shape and dtype as a

values inside are garbage until we fill them (not zeros)

clip

np.clip(a, -1, 1)

values < -1 become -1

values > 1 become 1

others stay same

allclose + assert

np.allclose(x, y)

checks if arrays are almost equal (good for floats)

assert np.allclose(x, y)

if not equal → stops immediately with AssertionError

keepdims (important)

row_sum = M.sum(axis=1, keepdims=True)

keepdims=True keeps shape like (rows, 1) instead of (rows,)

helps broadcasting when dividing each row by its sum

np.where

row_sums_safe = np.where(row_sum == 0, 1, row_sum)

if condition True → take 1

else → take row_sum

used to avoid divide by 0

Broadcasting (important missing topic)

broadcasting meaning

NumPy automatically matches shapes for operations

rule: compare from right side, dims must be same or 1

example: (200000, 50) can work with (50,) because (50,) behaves like (1, 50)

Vectorization (important missing topic)

vectorization meaning

doing work without python loops

numpy does it faster internally

Moving average (important missing topic)

moving average window w=20

output length = len(s) - w + 1

cumsum trick

cs = np.cumsum(s)

add 0 in start: cs = np.concatenate(([0.0], cs))

window_sums = cs[w:] - cs[:-w]

ma = window_sums / w

Timing (important missing topic)

why timing

to prove vectorized code is faster than loop

use

timeit or %timeit (in notebook)

float32 vs float64 (important missing topic)

float32

less memory, sometimes faster, but less precision (more rounding errors)

float64

more precision, safer, but more memory