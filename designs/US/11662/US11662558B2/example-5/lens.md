# Miniature camera lens, 5 elements, 1.89 mm, f/2.21

- lens: US11662558B2/example-5
- source: US11662558B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 2.21
- half_field_deg: 55.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 1.89 mm at f/2.21, with a half field of
55.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2645 | 0.23 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.338 | 0.3123 | air | asphere |
| 3 | infinity | 0.0674 | air | stop in the patent, stop |
| 4 | 6.244 | 0.5176 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -2.032 | 0.1517 | air | 4 in the patent, asphere |
| 6 | 2.0875 | 0.2556 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.3534 | 0.1858 | air | 6 in the patent, asphere |
| 8 | -7.1761 | 0.8975 | 1.54 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -0.8207 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.4187 | 0.4493 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 0.61 | 0.4931 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.4375 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.735 | 0.5423 | -1.5656 | 10.296 | -54.399 | 191.74 | -436.78 | 615.53 |
| 2 | 2.2949 | 1.0658 | -7.5265 | 143.26 | -1656.5 | 1.2275E+04 | -5.7428E+04 | 1.6451E+05 |
| 4 | -1.3046 | -0.086836 | 0.50146 | -26.684 | 394.9 | -3690.8 | 2.1661E+04 | -7.9346E+04 |
| 5 | 3.5792 | -0.77575 | 0.35572 | 6.34 | -65.83 | 291.65 | -732.19 | 890.15 |
| 6 | -15.8435 | -0.65769 | -0.26411 | 12.565 | -98.178 | 426.28 | -1142.5 | 1861.2 |
| 7 | 1.8885 | -0.40689 | -0.63691 | 7.7122 | -33.814 | 89.315 | -150.43 | 157.77 |
| 8 | 52.6087 | 0.16982 | -0.5948 | 1.1358 | 1.6276 | -11.398 | 23.692 | -25.872 |
| 9 | -1.0569 | 0.087148 | 0.065591 | -0.37162 | 0.20652 | 1.0729 | -2.532 | 2.5848 |
| 10 | -2.2561 | -0.71324 | 0.73165 | -0.9487 | 1.0534 | -0.84028 | 0.42419 | -0.11762 |
| 11 | -3.2905 | -0.38461 | 0.45771 | -0.43498 | 0.31049 | -0.15774 | 0.054341 | -0.011964 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -489.34 | 166.11 |
| 2 | -2.6253E+05 | 1.777E+05 |
| 4 | 1.6534E+05 | -1.5047E+05 |
| 5 | -128.36 | -554.93 |
| 6 | -1672.8 | 633.9 |
| 7 | -93.431 | 23.802 |
| 8 | 14.95 | -3.611 |
| 9 | -1.2818 | 0.24294 |
| 10 | 0.015777 | -0.0010236 |
| 11 | 0.0015103 | -8.2679E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.05 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 2.42 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. The calculated focal length is therefore 1.842 mm,
  not the printed 1.89 mm; with the usual third decimals of these plastics the difference gets
  smaller.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
