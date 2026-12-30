# Miniature camera lens, 6 elements, 2.11 mm, f/2.43

- lens: US11719912B2/example-1
- source: US11719912B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.43
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.11 mm at f/2.43, with a half field
of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1787 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7465 | 0.7407 | 1.54 / 55.9 | element 1, asphere |
| 2 | 1.7013 | 1.2105 | air | asphere |
| 3 | 5.8382 | 1.45 | 1.65 / 23.5 | element 2, asphere |
| 4 | 7.8946 | 0.1101 | air | asphere |
| 5 | 1.7204 | 0.7486 | 1.55 / 56.1 | element 3, asphere |
| 6 | -3.2586 | 0.2234 | air | asphere |
| 7 | -8.2824 | 0.41 | 1.67 / 20.3 | element 4, asphere |
| 8 | 5.8339 | 0.0872 | air | asphere |
| 9 | -85.65 | 0.8745 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.8722 | 0.5937 | air | asphere |
| 11 | 1.7621 | 0.5028 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.041 | 0.6065 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 44.5047 | 0.035048 | -0.012905 | 0.0031839 | -0.00052002 | 5.2429e-05 | -2.9434e-06 | 7.0115e-08 |
| 2 | -0.4597 | 0.062777 | -0.00078676 | -0.0092155 | 0.0030238 | 0.0030308 | -0.0015554 | 0.00012463 |
| 3 | 7.2852 | -0.023075 | -0.0039186 | -0.001734 | 0.0085768 | -0.00984 | 0.0046221 | -0.00077201 |
| 4 | -80 | -0.10782 | 0.10276 | 0.86634 | -4.4512 | 10.378 | -11.785 | 5.3677 |
| 5 | -1.8303 | -0.11895 | 0.26638 | -0.34848 | 0.39127 | -0.35368 | 0.46942 | -0.26054 |
| 6 | -3.712 | -0.21563 | 0.039258 | 0.40955 | -1.5044 | 3.1349 | -3.3362 | 1.5106 |
| 7 | -60.8933 | -0.4004 | 0.15796 | -0.28202 | 1.5964 | -2.7109 | 1.9395 | -0.49026 |
| 8 | -21.8775 | -0.10579 | -0.0051426 | -0.033778 | 0.4015 | -0.53514 | 0.2806 | -0.053906 |
| 9 | -38.0669 | 0.074032 | -0.12589 | -0.022274 | 0.22653 | -0.22263 | 0.089768 | -0.013424 |
| 10 | -2.5617 | -0.080648 | 0.10508 | -0.10734 | 0.082725 | -0.050856 | 0.020022 | -0.0030854 |
| 11 | -11.7617 | -0.095449 | -0.1158 | 0.15747 | -0.099573 | 0.034409 | -0.0060191 | 0.00041645 |
| 12 | -2.752 | -0.14087 | 0.069392 | -0.02385 | 0.0053953 | -0.0007814 | 6.5227e-05 | -2.3868e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.033 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.081 mm and the patent prints 2.11. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
