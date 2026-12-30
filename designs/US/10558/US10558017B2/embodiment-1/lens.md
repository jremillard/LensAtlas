# Miniature camera lens, 7 elements, 3.57 mm, f/1.799

- lens: US10558017B2/embodiment-1
- source: US10558017B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 1.799
- half_field_deg: 38.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.57 mm at f/1.799, with a half field of
38.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.708 | 0.449 | 1.544 / 56.1 | element 1, asphere |
| 2 | 2.828 | 0.057 | air | asphere |
| 3 | 1.283 | 0.19 | 1.733 / 48.9 | element 2, asphere |
| 4 | 1.27 | 0.171 | air | asphere |
| 5 | 5.991 | 0.626 | 1.544 / 56.1 | element 3, asphere |
| 6 | -2.436 | 0.03 | air | asphere |
| 7 | -3.94 | 0.23 | 1.64 / 22.4 | element 4, asphere |
| 8 | 10.381 | 0.265 | air | asphere |
| 9 | -4 | 0.409 | 1.64 / 22.4 | element 5, asphere |
| 10 | 24.364 | 0.13 | air | asphere |
| 11 | 2.464 | 0.6 | 1.73 / 40.5 | element 6, asphere |
| 12 | -3.086 | 0.326 | air | asphere |
| 13 | -2.200293 | 0.25 | 1.535 / 56.1 | element 7, asphere |
| 14 | 2.289323 | 0.175 | air | asphere |
| 15 | infinity | 0.21 | 1.516 / 64.16 |  |
| 16 | infinity | 0.483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.26565 | 0.008276 | 0.058618 | -0.20171 | 0.46028 | -0.58432 | 0.39477 | -0.11356 |
| 2 | 5.2738 | -0.22229 | -0.045978 | 0.72651 | -1.326 | 1.1412 | -0.488 | 0.077791 |
| 3 | -2.8826 | -0.20797 | -0.049552 | 0.73644 | -1.296 | 1.0986 | -0.4543 | 0.075975 |
| 4 | -0.5629 | -0.044593 | -0.069959 | 0.56603 | -1.3938 | 1.98 | -1.5452 | 0.53797 |
| 5 | 22.063 | -0.049965 | 0.018282 | -0.31006 | 0.55134 | -0.60359 | 0.19576 | 0.054056 |
| 6 | -14.762 | -0.11175 | 0.092042 | -0.35099 | 0.48468 | -0.64509 | 0.59401 | -0.21074 |
| 7 | 7.4874 | -0.23868 | 0.19735 | -0.35511 | 0.51031 | -0.76705 | 0.82343 | -0.33978 |
| 8 | -39.287 | -0.22185 | 0.15889 | -0.12148 | 0.056467 | 0.010774 | -0.016089 | 0.0033268 |
| 9 | 12.005 | -0.012639 | 0.028388 | -0.028904 | 0.010411 | -0.0018561 | -8.2665E-07 | 3.5025E-05 |
| 10 | 70.464 | -0.46332 | 0.71809 | -1.0007 | 0.9885 | -0.64261 | 0.24233 | -0.038903 |
| 11 | -14.787 | -0.1402 | 0.21162 | -0.27837 | 0.19584 | -0.090443 | 0.025158 | -0.0031283 |
| 12 | -33.629 | 0.059237 | 0.020232 | -0.082228 | 0.05381 | -0.017608 | 0.0029967 | -2.1725E-04 |
| 13 | -16.211 | -0.10986 | 0.011312 | 0.032894 | -0.019458 | 0.0048266 | -5.6163E-04 | 2.4734E-05 |
| 14 | -1.3828 | -0.17586 | 0.082057 | -0.030848 | 0.0076126 | -0.0011051 | 8.4206E-05 | -2.5513E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
