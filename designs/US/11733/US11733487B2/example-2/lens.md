# Miniature camera lens, 6 elements, 5.48 mm, f/1.85

- lens: US11733487B2/example-2
- source: US11733487B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.48 mm at f/1.85, with a
half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7047 | air | 0 in the patent, stop |
| 2 | 1.9211 | 0.9014 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.172 | 0.1345 | air | 2 in the patent, asphere |
| 4 | 119.3709 | 0.2704 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 6.559 | 0.451 | air | 4 in the patent, asphere |
| 6 | 7.696 | 0.2792 | 1.62 / 26 | 5 in the patent, element 3, asphere |
| 7 | 6.1455 | 0.2883 | air | 6 in the patent, asphere |
| 8 | 14.498 | 0.3204 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 16.9539 | 0.5241 | air | 8 in the patent, asphere |
| 10 | 9.5579 | 0.5469 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -4.5167 | 0.7405 | air | 10 in the patent, asphere |
| 12 | 14.0784 | 0.5001 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 1.7522 | 0.7069 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2262 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.3704 | -0.0041181 | -0.0067713 | 0.01413 | -0.020997 | 0.01615 | -0.0059717 | 6.6527e-05 | 0.0006139 | -0.00013952 |
| 3 | -55.766 | -0.01377 | 0.024185 | -0.049866 | 0.099059 | -0.12684 | 0.098519 | -0.045545 | 0.011543 | -0.0012357 |
| 4 | 98.9809 | -0.032062 | 0.067553 | -0.074279 | 0.10998 | -0.14549 | 0.12706 | -0.066305 | 0.018862 | -0.0022376 |
| 5 | 10.5248 | -0.010881 | 0.047929 | -0.00026113 | -0.054241 | 0.091844 | -0.096911 | 0.074282 | -0.035095 | 0.0074807 |
| 6 | -6.2866 | -0.10624 | 0.12893 | -0.37459 | 0.74099 | -1.0189 | 0.91626 | -0.51257 | 0.16039 | -0.021097 |
| 7 | 0 | -0.11926 | 0.12589 | -0.25207 | 0.36739 | -0.38862 | 0.27397 | -0.12084 | 0.030008 | -0.0031264 |
| 8 | -63.0406 | -0.1189 | 0.080098 | -0.060893 | 0.041286 | -0.019322 | 0.0026167 | 0.0023245 | -0.0011385 | 0.00015191 |
| 9 | 46.5275 | -0.11574 | 0.0504 | -0.015963 | 0.00035916 | 0.0038049 | -0.002046 | 0.00050635 | -6.938e-05 | 4.5786e-06 |
| 10 | -99 | -0.016473 | -0.022702 | 0.020255 | -0.011293 | 0.0044494 | -0.0012661 | 0.00023384 | -2.3668e-05 | 9.7483e-07 |
| 11 | -43.1581 | -0.067228 | 0.041071 | -0.028195 | 0.017326 | -0.0070157 | 0.0017231 | -0.00024833 | 1.936e-05 | -6.3061e-07 |
| 12 | -24.9104 | -0.2395 | 0.11905 | -0.034199 | 0.0065243 | -0.00084316 | 7.2758e-05 | -4.0086e-06 | 1.2744e-07 | -1.7786e-09 |
| 13 | -9.643 | -0.093248 | 0.038392 | -0.010206 | 0.0018448 | -0.00023365 | 2.0411e-05 | -1.1709e-06 | 3.9624e-08 | -5.9571e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.15 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.354 mm and the patent prints 5.48. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
