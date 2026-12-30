# Miniature camera lens, 6 elements, 5.49 mm, f/1.85

- lens: US11733487B2/example-4
- source: US11733487B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.49 mm at f/1.85, with a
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
| 1 | infinity | -0.7188 | air | 0 in the patent, stop |
| 2 | 1.9268 | 0.9098 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 9.1047 | 0.1679 | air | 2 in the patent, asphere |
| 4 | -12.0642 | 0.3206 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 13.5206 | 0.372 | air | 4 in the patent, asphere |
| 6 | 6.489 | 0.2624 | 1.62 / 26 | 5 in the patent, element 3, asphere |
| 7 | 6.4398 | 0.3111 | air | 6 in the patent, asphere |
| 8 | 16.5266 | 0.32 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 22.8715 | 0.5736 | air | 8 in the patent, asphere |
| 10 | -150 | 0.527 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -3.219 | 0.6785 | air | 10 in the patent, asphere |
| 12 | 12.9962 | 0.5 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 1.6837 | 0.714 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2332 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2742 | -0.0022465 | -0.0068188 | 0.017802 | -0.028428 | 0.026134 | -0.01362 | 0.003459 | -0.00017538 | -6.2079e-05 |
| 3 | -23.4811 | -0.012328 | 0.025259 | -0.06167 | 0.12501 | -0.15951 | 0.1242 | -0.057847 | 0.014748 | -0.0015741 |
| 4 | 0 | -0.010827 | 0.056093 | -0.086083 | 0.13885 | -0.17329 | 0.14024 | -0.068453 | 0.018276 | -0.0020236 |
| 5 | 6.0652 | -0.0035806 | 0.063088 | -0.048464 | -0.049304 | 0.25552 | -0.40793 | 0.33653 | -0.14317 | 0.025012 |
| 6 | -16.4839 | -0.11019 | 0.14102 | -0.47009 | 1.073 | -1.6386 | 1.578 | -0.92167 | 0.29621 | -0.039763 |
| 7 | -16.1639 | -0.10072 | 0.051088 | -0.027389 | -0.083956 | 0.2028 | -0.22498 | 0.13929 | -0.046045 | 0.0064299 |
| 8 | -19.1005 | -0.085646 | 0.031332 | -0.029447 | 0.054326 | -0.065638 | 0.043531 | -0.015513 | 0.0027597 | -0.00018848 |
| 9 | 89.1961 | -0.075128 | 0.013041 | -0.00038622 | 0.0084805 | -0.013327 | 0.0091685 | -0.0032064 | 0.00055486 | -3.7773e-05 |
| 10 | 99 | -0.0088203 | -0.030361 | 0.023024 | -0.011125 | 0.0037614 | -0.00094847 | 0.00016441 | -1.5929e-05 | 6.1552e-07 |
| 11 | -21.0141 | -0.074885 | 0.047221 | -0.031843 | 0.01917 | -0.0076731 | 0.0018835 | -0.00027336 | 2.1536e-05 | -7.09e-07 |
| 12 | -21.3786 | -0.23502 | 0.12169 | -0.037068 | 0.0074515 | -0.0009987 | 8.8008e-05 | -4.8931e-06 | 1.5566e-07 | -2.1611e-09 |
| 13 | -8.945 | -0.091731 | 0.039062 | -0.01068 | 0.0019422 | -0.00024096 | 2.0037e-05 | -1.0665e-06 | 3.2964e-08 | -4.5146e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.15 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.358 mm and the patent prints 5.49. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
