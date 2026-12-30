# Miniature camera lens, 9 elements, 2.198 mm, f/1.8

- lens: US11947085B2/embodiment-1
- source: US11947085B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.198
- f_number: 1.8
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 2.198 mm at f/1.8, with a
half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.671 | air | stop |
| 2 | -5.309 | 1.104 | 1.5444 / 56.43 | 1 in the patent, element 1, asphere |
| 3 | 2.18 | 0.269 | air | 2 in the patent, asphere |
| 4 | 2.04 | 0.473 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 2.994 | 0.768 | air | 4 in the patent, asphere |
| 6 | 4.904 | 0.433 | 1.5444 / 56.43 | 5 in the patent, element 3, asphere |
| 7 | -7.577 | 0.276 | air | 6 in the patent, asphere |
| 8 | 81.371 | 0.508 | 1.5444 / 56.43 | 7 in the patent, element 4, asphere |
| 9 | -3.823 | 0.05 | air | 8 in the patent, asphere |
| 10 | 57.063 | 0.576 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -11.298 | 0.05 | air | 10 in the patent, asphere |
| 12 | 3.185 | 0.34 | 1.68 / 18.4 | 11 in the patent, element 6, asphere |
| 13 | 2.148 | 0.143 | air | 12 in the patent, asphere |
| 14 | 24.241 | 0.503 | 1.5444 / 56.43 | 13 in the patent, element 7, asphere |
| 15 | 4.475 | 0.176 | air | 14 in the patent, asphere |
| 16 | 5.068 | 0.856 | 1.5444 / 56.43 | 15 in the patent, element 8, asphere |
| 17 | -1.43 | 0.05 | air | 16 in the patent, asphere |
| 18 | 1.639 | 0.506 | 1.6032 / 28.29 | 17 in the patent, element 9, asphere |
| 19 | 0.87 | 0.852 | air | 18 in the patent, asphere |
| 20 | infinity | 0.298 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.341 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -30.227 | 0.029744 | -0.0094248 | 0.0025397 | -0.00050104 | 6.8818e-05 | -6.3405e-06 | 3.7337e-07 | -1.2696e-08 | 1.8993e-10 |
| 3 | -3.2689 | 0.014411 | 0.12271 | -0.22382 | 0.29249 | -0.25146 | 0.14905 | -0.059871 | 0.014204 | -0.001449 |
| 4 | -0.84161 | -0.086834 | 0.29369 | -0.5249 | 0.73389 | -0.59554 | 0.23588 | -0.0022961 | -0.029569 | 0.0066238 |
| 5 | 4.0127 | -0.052197 | 0.50868 | -1.4083 | 2.8337 | -3.3289 | 2.1464 | -0.57328 |  |  |
| 6 | 3.8799 | -0.0085844 | 0.026807 | -0.075846 | 0.1029 | -0.051698 |  |  |  |  |
| 7 | -10 | -0.046586 | 0.00073899 | -0.0036751 | 0.020991 | -0.029154 | 0.016808 | -0.0064459 |  |  |
| 8 | -10 | -0.038309 | 0.021777 | -0.098007 | 0.19483 | -0.13354 | 0.030902 |  |  |  |
| 9 | 5.0795 | -0.085821 | -0.297 | 0.95182 | -1.3901 | 1.3059 | -0.73934 | 0.2225 | -0.027 |  |
| 10 | 10 | -0.04422 | -0.29562 | 0.64273 | -0.68614 | 0.49385 | -0.23572 | 0.065309 | -0.0078654 |  |
| 11 | 9.7666 | -0.28878 | 0.58491 | -0.67752 | 0.38004 | -0.093489 | 0.0052526 | 0.00084959 |  |  |
| 12 | -8.3811 | -0.49541 | 0.68237 | -0.61725 | 0.50752 | -0.56129 | 0.49231 | -0.24919 | 0.065011 | -0.0068123 |
| 13 | -6.8568 | -0.13713 | -0.023585 | 0.23402 | -0.26282 | 0.14196 | -0.041812 | 0.0065013 | -0.00042133 |  |
| 14 | 10 | 0.043208 | -0.11806 | 0.044849 | 0.12317 | -0.17514 | 0.10149 | -0.030655 | 0.004774 | -0.00030445 |
| 15 | 3.5317 | -0.11761 | 0.0057722 | 0.049137 | -0.047399 | 0.022487 | -0.0061471 | 0.00085846 | -2.7047e-05 | -3.8391e-06 |
| 16 | 2.5858 | 0.034693 | -0.14467 | 0.17811 | -0.12251 | 0.051638 | -0.013896 | 0.0023127 | -0.00021412 | 8.3474e-06 |
| 17 | -0.71771 | 0.20411 | -0.13233 | 0.11705 | -0.06601 | 0.021946 | -0.0044304 | 0.00053951 | -3.6652e-05 | 1.0726e-06 |
| 18 | -1.141 | -0.22717 | 0.16595 | -0.082346 | 0.026968 | -0.0058255 | 0.00081662 | -7.1065e-05 | 3.4689e-06 | -7.2241e-08 |
| 19 | -4.0087 | -0.088216 | 0.066 | -0.031011 | 0.0090474 | -0.001675 | 0.00019597 | -1.3973e-05 | 5.5153e-07 | -9.2001e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.198 | mm | 0.0088 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 2.671 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
