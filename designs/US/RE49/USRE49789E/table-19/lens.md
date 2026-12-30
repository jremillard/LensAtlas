# Camera lens, 7 elements, 3.91 mm, f/1.67

- lens: USRE49789E/table-19
- source: USRE49789E
- example: Embodiment 7 (Table 19), in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens assembly". It
has 7 elements and 14 aspheric surfaces. The focal length is 3.91 mm at f/1.67.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.1091 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.38.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.677 | 0.7364 | 1.546 / 56.1 | element 1, asphere |
| 2 | 5.6504 | 0.1491 | air | asphere |
| 3 | 5.5717 | 0.23 | 1.6656 / 20.4 | element 2, asphere |
| 4 | 3.589 | 0.208 | air | asphere |
| 5 | 12.1907 | 0.4758 | 1.546 / 56.1 | element 3, asphere |
| 6 | -9.406 | 0.06 | air | asphere |
| 7 | -58.4894 | 0.2539 | 1.6656 / 20.4 | element 4, asphere |
| 8 | 12.4212 | 0.1608 | air | asphere |
| 9 | -12.7628 | 0.2891 | 1.6656 / 20.4 | element 5, asphere |
| 10 | -16.5685 | 0.1617 | air | asphere |
| 11 | 9.3158 | 0.4868 | 1.546 / 56.1 | element 6, asphere |
| 12 | -1.7122 | 0.3004 | air | asphere |
| 13 | -2.9542 | 0.3262 | 1.5371 / 55.7 | element 7, asphere |
| 14 | 1.6722 | 0.3045 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.5573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0566 | -0.01903 | 0.075352 | -0.25016 | 0.48666 | -0.60904 | 0.48019 | -0.23186 | 0.061452 | -0.00677 |
| 2 | -9.5792 | -0.05464 | 0.012288 | 0.026543 | -0.07778 | 0.09976 | -0.08442 | 0.045863 | -0.01418 | 0.001875 |
| 3 | -11.2918 | -0.1189 | 0.1295 | -0.21427 | 0.77503 | -1.6828 | 2.1105 | -1.5152 | 0.57618 | -0.08748 |
| 4 | -4.6149 | -0.07074 | -0.02468 | 0.72864 | -3.2732 | 9.7183 | -18.78 | 22.425 | -14.954 | 4.2738 |
| 5 | 75.497 | -0.06687 | 0.080941 | -0.69384 | 2.0745 | -3.6917 | 3.3671 | -0.56571 | -1.4283 | 0.8468 |
| 6 | 48.6557 | -0.10324 | -0.06914 | 0.20517 | -1.0637 | 2.6216 | -3.6931 | 3.2825 | -1.7308 | 0.40448 |
| 7 | 99 | -0.24602 | 0.42832 | -1.479 | 2.9561 | -3.6749 | 2.7958 | -0.97928 | -0.11882 | 0.13513 |
| 8 | 51.3574 | -0.18124 | 0.21875 | -0.23501 | -0.23922 | 0.95595 | -1.1901 | 0.75466 | -0.25232 | 0.03737 |
| 9 | 92.9118 | -0.16076 | 0.25397 | -0.49472 | 1.188 | -2.6258 | 3.5744 | -2.7909 | 1.1589 | -0.19827 |
| 10 | -44.7911 | -0.15446 | -0.14282 | 0.71051 | -1.2868 | 1.3156 | -0.8328 | 0.3378 | -0.08175 | 0.008872 |
| 11 | 35.4018 | -0.02335 | -0.19653 | 0.088314 | 0.47121 | -1.093 | 1.0875 | -0.58336 | 0.16465 | -0.01912 |
| 12 | -9.047 | 0.033003 | -0.15378 | 0.20922 | -0.14299 | 0.043131 | 0.001588 | -0.0046 | 0.001126 | -9e-05 |
| 13 | -1.4352 | -0.26632 | 0.20595 | -0.11276 | 0.06619 | -0.02953 | 0.008236 | -0.00136 | 0.000123 | -4.7e-06 |
| 14 | -14.7187 | -0.16128 | 0.13708 | -0.08835 | 0.040417 | -0.0129 | 0.002751 | -0.00037 | 2.81e-05 | -9.1e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Table 19 prints the refractive indices with two decimals only (1.55, 1.67, 1.54). The seven focal
  lengths of the single lenses in Table 21 give the full values, and all lenses of one glass agree:
  1.546, 1.6656 and 1.5371. They are entered here. The focal length of the whole lens is then 3.912
  mm, as printed (3.91); with the rounded indices it is 3.865 mm.
