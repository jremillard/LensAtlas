# Miniature camera lens, 5 elements, 4.29 mm, f/2.1

- lens: US11733489B2/embodiment-5
- source: US11733489B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.29
- f_number: 2.1
- half_field_deg: 38.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.29 mm at
f/2.1, with a half field of 38.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.596 | 0.866 | 1.54 / 56 | element 1, asphere |
| 2 | 1.832 | 1.29 | air | asphere |
| 3 | infinity | 0.058 | air | stop |
| 4 | 10.361 | 2.063 | 1.54 / 56 | element 2, asphere |
| 5 | -1.917 | 0.036 | air | asphere |
| 6 | 6.641 | 1.215 | 1.64 / 22.5 | element 3, asphere |
| 7 | 1.918 | 0.525 | air | asphere |
| 8 | 5.543 | 2.026 | 1.69 / 53.2 | element 4, asphere |
| 9 | -4.446 | 0.035 | air | asphere |
| 10 | -11.235 | 0.67 | 1.64 / 22.5 | element 5, asphere |
| 11 | 25.732 | 0.974 | air | asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7524 | 0.017757 | -0.0044838 | 0.00032464 | 4.939e-05 | -2.8722e-05 | 5.5068e-06 | -4.0944e-07 |
| 2 | -0.043877 | 0.045892 | 0.0052528 | -0.0036077 | -0.00043753 | 0.0015141 | -0.00041663 | 2.1334e-06 |
| 4 | 20.351 | 0.007962 | -0.010829 | 0.012315 | -0.0091609 | 0.0034208 | -0.00062165 | 4.276e-05 |
| 5 | -0.6682 | 0.037782 | -0.020206 | 0.0075468 | -0.0021205 | 0.00031353 | -1.2523e-05 | -1.2861e-06 |
| 6 | 4.4486 | -0.0076801 | -0.0014553 | 0.002086 | -0.0014266 | 0.00042637 | -6.4046e-05 | 4.1444e-06 |
| 7 | -4.5942 | -0.014066 | 0.013935 | -0.0043365 | 0.00041008 | 0.0001444 | -4.9883e-05 | 4.8962e-06 |
| 8 | -8.3499 | -0.00095683 | 0.0021021 | -0.00012226 | -5.0384e-05 |  |  |  |
| 9 | 0.78071 | -0.0026076 | -0.00087479 | 0.0004089 | -4.1108e-05 |  |  |  |
| 10 | -65.537 | -0.0253 | 0.00015776 | 9.3293e-05 | 0.00013285 | -7.4365e-06 | -2.4785e-06 | 2.5995e-07 |
| 11 | 116.68 | -0.004375 | -0.00087066 | 0.0005888 | -7.7744e-05 | 2.8849e-06 | 7.9615e-07 | -1.2012e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.055 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.338 mm and the patent prints 4.29. Real rays focus sharply at the
  printed image plane.
