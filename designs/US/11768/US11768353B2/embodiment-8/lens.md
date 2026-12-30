# Miniature camera lens, 4 elements, 2.78 mm

- lens: US11768353B2/embodiment-8
- source: US11768353B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.78
- f_number: not given
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.78 mm, with a half field of 40.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | 0 in the patent, stop |
| 2 | 1.7241 | 0.7336 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -84.7556 | 0.2926 | air | 2 in the patent, asphere |
| 4 | 6.9499 | 0.2466 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4083 | 0.2458 | air | 4 in the patent, asphere |
| 6 | 500 | 0.7957 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.6698 | 0.03 | air | 6 in the patent, asphere |
| 8 | 150 | 0.4077 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6703 | 0.5199 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.348 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2212 | -0.065905 | 0.62318 | -10.028 | 86.871 | -462.1 | 1521.1 | -3017.3 | 3301.1 | -1529.1 |
| 3 | 99 | -0.23411 | 0.8327 | -7.0883 | 38.378 | -136.51 | 312.16 | -433.68 | 327.9 | -101.66 |
| 4 | -94.9027 | -0.68461 | 2.7392 | -11.557 | 26.858 | -10.24 | -104.56 | 277.29 | -300.61 | 125.04 |
| 5 | 4.3801 | -0.8182 | 3.2556 | -12.392 | 34.148 | -66.31 | 90.339 | -81.637 | 43.568 | -10.33 |
| 6 | -99 | -0.33947 | 0.49873 | 0.86527 | -10.634 | 39.897 | -86.058 | 109.36 | -75.088 | 21.343 |
| 7 | -1.0454 | 0.71129 | -2.6584 | 9.1759 | -23.421 | 41.049 | -47.502 | 34.341 | -13.915 | 2.3952 |
| 8 | 99 | -0.58885 | 1.1284 | -1.4297 | 1.0533 | -0.34439 | -0.034047 | 0.062832 | -0.018202 | 0.0017977 |
| 9 | -5.3761 | -0.28851 | 0.39809 | -0.40354 | 0.26987 | -0.11837 | 0.033544 | -0.0058662 | 0.00056831 | -2.2891e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.029 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.755 mm and the patent prints 2.78. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
