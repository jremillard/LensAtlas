# Miniature camera lens, 7 elements, 2.36 mm, f/2.4

- lens: US11567295B2/example-6
- source: US11567295B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.4
- half_field_deg: 67.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The patent prints no focal length; the table
gives 2.349 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3915 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.95 | 1.64 / 60.2 | element 1 |
| 2 | 3.3979 | 1.3079 | air |  |
| 3 | -14.7955 | 1.2163 | 1.55 / 56.11 | element 2, asphere |
| 4 | 14.7133 | 0.5044 | air | asphere |
| 5 | 5.1469 | 2.9535 | 1.81 / 46.59 | element 3 |
| 6 | -6.1642 | 0.4215 | air |  |
| 7 | 5.983 | 0.8455 | 1.55 / 56.11 | element 4, asphere |
| 8 | -2.2498 | 0.035 | air | asphere |
| 9 | -65.7978 | 0.37 | 1.67 / 20.37 | element 5, asphere |
| 10 | 2.8209 | 0.5445 | air | asphere |
| 11 | -68.7555 | 0.83 | 1.55 / 56.11 | element 6, asphere |
| 12 | -2.1737 | 0.1359 | air | asphere |
| 13 | 3.0029 | 0.3779 | 1.55 / 56.11 | element 7, asphere |
| 14 | 1.1932 | 0.2316 | air | asphere |
| 15 | infinity | 0.21 | 1.53 / 55.77 |  |
| 16 | infinity | 1.0673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -31.4584 | 0.023646 | -0.0043779 | 0.0010025 | -0.00016326 | 1.8522e-05 | -1.246e-06 | 3.5064e-08 |
| 4 | 37.4917 | 0.033998 | -0.0048003 | 0.0027339 | -0.0010697 | 0.00033975 | -5.7373e-05 | 3.4741e-06 |
| 7 | -4.3107 | -0.020887 | -0.12809 | 0.58057 | -1.8105 | 3.0302 | -2.6713 | 0.94607 |
| 8 | -1.9398 | -0.079458 | 0.083445 | -0.21549 | 0.26219 | -0.21697 | 0.10507 | -0.02483 |
| 9 | 99.99 | -0.067415 | 0.13182 | -0.25531 | 0.29391 | -0.20579 | 0.081274 | -0.013587 |
| 10 | -7.0581 | 0.012438 | 0.029412 | -0.044057 | 0.033828 | -0.014741 | 0.003323 | -0.00028092 |
| 11 | -57.3824 | 0.01809 | -0.048689 | 0.05352 | -0.03154 | 0.010681 | -0.0019226 | 0.00011981 |
| 12 | -5.6645 | -0.061669 | 0.015629 | -0.022107 | 0.030731 | -0.01364 | 0.0025241 | -0.00017116 |
| 13 | -38.1675 | -0.20421 | -0.015988 | 0.067432 | -0.027104 | 0.0049756 | -0.00045125 | 1.6412e-05 |
| 14 | -4.2324 | -0.16656 | 0.081705 | -0.028464 | 0.0066871 | -0.00098937 | 8.1868e-05 | -2.8667e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.013 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.0673 | mm | 0.047 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 2.349 mm and the patent prints 2.36. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
