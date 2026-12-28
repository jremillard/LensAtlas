# Wide-angle lens, 6 elements, 3.35 mm, f/2.27

- lens: US10054791B2/example-2
- source: US10054791B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.27
- half_field_deg: 61.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 3.35 mm at f/2.27, with a half field of
61.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3783 | 1.0112 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 3.1881 | 2.5131 | air | asphere |
| 3 | -13.4465 | 2.5001 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -8.0867 | 1.67 | air | asphere |
| 5 | infinity | 0.2499 | air | stop |
| 6 | 63.953 | 0.8632 | 1.92286 / 18.9 | element 3 |
| 7 | 15.0562 | 1.6101 | air |  |
| 8 | 10.5055 | 2.0399 | 1.8061 / 40.93 | element 4, asphere |
| 9 | -7.6909 | 0.1549 | air | asphere |
| 10 | 10.4629 | 2.8474 | 1.61881 / 63.85 | element 5, asphere |
| 11 | -4.9605 | 0.2699 | air | asphere |
| 12 | -4.2728 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -25.9702 | 4.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0015654 | -5.8089014E-05 | 1.7351094E-06 | 5.0519007E-08 | 3.2883104E-10 | -4.0227881E-11 | -2.2293092E-12 |
| 2 | -0.01965248 | -2.8201766E-04 | 2.3925431E-05 | -2.6455255E-06 | -9.3781604E-07 | -2.4352323E-08 | 4.7205806E-09 |
| 3 | 3.987405 | -2.4589817E-05 | -1.4718131E-04 | 3.3461694E-05 | -2.5125247E-06 | -2.1118172E-07 | 4.6863149E-08 |
| 4 | -3.9118623 | -1.3639095E-04 | 3.5103502E-05 | 7.6640931E-06 | -2.0643524E-06 | -1.5804988E-08 | 7.0019599E-08 |
| 8 | -3.3378548 | 3.4548187E-04 | -9.7186039E-05 | -3.0722073E-06 | -1.7446341E-06 | 3.2937745E-07 | -5.3243745E-08 |
| 9 | -1.065770611 | -1.0411375E-04 | -5.3459088E-05 | 1.0501901E-07 | -8.1956928E-07 | -3.2259681E-08 | -1.3452632E-09 |
| 10 | -0.59058586 | -4.2403539E-05 | -4.4562616E-06 | 7.9299463E-07 | 3.3983273E-08 | 4.1915724E-08 | -7.9359766E-09 |
| 11 | -0.02930078 | 1.7967529E-05 | 1.3278971E-05 | 6.4335672E-07 | -4.4569123E-08 | 2.3208298E-08 | -7.7610359E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3499 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
