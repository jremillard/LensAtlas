# Miniature camera lens, 7 elements, 4.367 mm, f/1.7

- lens: US11209618B2/embodiment-1
- source: US11209618B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.367
- f_number: 1.7
- half_field_deg: 39.125
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising seven lenses of +−++−+− refractive powers". It has 7 elements and 14 aspheric surfaces.
The focal length is 4.367 mm at f/1.7, with a half field of 39.125 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.391 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.139 | 0.679 | 1.5385 / 55.93 | element 1, asphere |
| 2 | 31.782 | 0.071 | air | asphere |
| 3 | 3.78 | 0.263 | 1.69 / 31 | element 2, asphere |
| 4 | 2.113 | 0.302 | air | asphere |
| 5 | 6.9 | 0.371 | 1.5449 / 55.93 | element 3, asphere |
| 6 | 7.198 | 0.16 | air | asphere |
| 7 | 6.178 | 0.402 | 1.5449 / 55.93 | element 4, asphere |
| 8 | -9.633 | 0.36 | air | asphere |
| 9 | -1.528 | 0.245 | 1.6355 / 23.97 | element 5, asphere |
| 10 | -2.111 | 0.039 | air | asphere |
| 11 | 2.708 | 0.459 | 1.5449 / 55.93 | element 6, asphere |
| 12 | 3.941 | 0.304 | air | asphere |
| 13 | 2.136 | 0.707 | 1.5403 / 55.69 | element 7, asphere |
| 14 | 1.529 | 0.432 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.50226 | -0.014284 | 0.025602 | -0.049996 | 0.047395 | -0.025999 | 0.00856 | -0.0015363 |
| 2 | 567.91 | -0.053058 | 0.092456 | -0.097796 | 0.063144 | -0.023871 | 0.0042725 | -4.8268E-04 |
| 3 | 6.0695 | -0.16747 | 0.19521 | -0.20796 | 0.15367 | -0.07906 | 0.023118 | -0.003108 |
| 4 | 0.81602 | -0.14826 | 0.1622 | -0.20832 | 0.19146 | -0.11697 | 0.039166 | -0.0056033 |
| 5 | 23.918 | -0.034441 | -0.0052511 | -0.016968 | 0.015157 | -0.0061204 | 0.0015038 | -3.8898E-04 |
| 6 | 24.138 | -0.050487 | -0.0031343 | -0.020752 | 0.012591 | -0.0070312 | 0.0015018 | 5.5041E-05 |
| 7 | -6.7684 | -0.042986 | 0.002013 | -0.019987 | 0.011724 | -0.0071352 | 0.001685 | -8.3344E-05 |
| 8 | 4.6872 | -0.033728 | 0.012884 | -0.035729 | 0.017268 | 0.0058535 | -0.0068371 | 0.0016686 |
| 9 | -4.1334 | 0.013187 | 0.011392 | -0.068712 | 0.070049 | -0.029025 | 0.0048568 | -2.2576E-04 |
| 10 | -0.14849 | 0.071144 | -0.063124 | 0.050824 | -0.020503 | 0.0049654 | -8.1058E-04 | 7.144E-05 |
| 11 | -11.511 | 0.071144 | -0.082136 | 0.041546 | -0.015232 | 0.0029211 | -2.0609E-04 | -5.5202E-07 |
| 12 | -10.908 | 0.046054 | -0.029411 | 0.0047914 | -2.8424E-04 | -1.5523E-05 | -7.021E-07 | -3.9937E-08 |
| 13 | -1.1284 | -0.18742 | 0.057 | -0.0091257 | 7.5224E-04 | -3.8045E-04 | -1.9427E-06 | 1.0471E-07 |
| 14 | -0.80211 | -0.17632 | 0.059865 | -0.017129 | 0.0032707 | 9.8853E-06 | 2.3928E-05 | -6.1954E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.367 | mm | 0.0175 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
