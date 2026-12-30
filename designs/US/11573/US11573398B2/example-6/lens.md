# Miniature camera lens, 6 elements, 5.5 mm, f/1.92

- lens: US11573398B2/example-6
- source: US11573398B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 1.92
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.5 mm at f/1.92, with a
half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6296 | air | 0 in the patent, stop |
| 2 | 1.9349 | 0.911 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.8072 | 0.101 | air | 2 in the patent, asphere |
| 4 | 11.2869 | 0.3054 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.4692 | 0.437 | air | 4 in the patent, asphere |
| 6 | 171.8159 | 0.4193 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 152.4722 | 0.2955 | air | 6 in the patent, asphere |
| 8 | 20.5835 | 0.3363 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 41.7281 | 0.5516 | air | 8 in the patent, asphere |
| 10 | 21.8723 | 0.8583 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.4872 | 0.4676 | air | 10 in the patent, asphere |
| 12 | -1.4842 | 0.574 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -37.8053 | 0.559 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2247 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0902 | 0.0034324 | -0.023632 | 0.075846 | -0.14205 | 0.16345 | -0.11703 | 0.050648 | -0.012123 | 0.0012242 |
| 3 | -97.9622 | -0.023058 | 0.017295 | 0.014533 | -0.038521 | 0.030601 | -0.0077251 | -0.004002 | 0.002995 | -0.00053386 |
| 4 | 58.6694 | -0.063052 | 0.056606 | 0.01902 | -0.10586 | 0.14132 | -0.10779 | 0.050088 | -0.013195 | 0.0015549 |
| 5 | 3.8422 | -0.023497 | 0.0028536 | 0.28689 | -1.0528 | 2.1928 | -2.7986 | 2.1519 | -0.91284 | 0.16448 |
| 6 | 98 | -0.062307 | 0.026535 | -0.07012 | 0.094107 | -0.059227 | -0.037564 | 0.099343 | -0.071137 | 0.018338 |
| 7 | -99 | -0.082998 | 0.039784 | -0.021394 | -0.099916 | 0.24739 | -0.27322 | 0.16693 | -0.055002 | 0.0076704 |
| 8 | 77.3246 | -0.11762 | 0.066852 | -0.049789 | -0.016194 | 0.059125 | -0.048014 | 0.02137 | -0.0055437 | 0.00064691 |
| 9 | 0 | -0.10882 | 0.067407 | -0.056067 | 0.029027 | -0.011954 | 0.0066084 | -0.0028383 | 0.00061821 | -5.1404e-05 |
| 10 | -10.3725 | -0.057946 | 0.0073038 | 0.019548 | -0.024909 | 0.012449 | -0.0033591 | 0.00051536 | -4.1198e-05 | 1.2631e-06 |
| 11 | -0.7382 | -0.0059862 | -0.010475 | 0.028958 | -0.020821 | 0.0075356 | -0.0015475 | 0.00018333 | -1.1719e-05 | 3.1377e-07 |
| 12 | -2.9012 | -0.032014 | 0.0096725 | -0.001205 | 0.00042592 | -0.0001366 | 2.2083e-05 | -1.898e-06 | 8.4529e-08 | -1.5473e-09 |
| 13 | 98 | 0.029045 | -0.021104 | 0.006514 | -0.0012229 | 0.00014312 | -1.0164e-05 | 3.8394e-07 | -4.3498e-09 | -8.4451e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.13 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.385 mm and the patent prints 5.50. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
