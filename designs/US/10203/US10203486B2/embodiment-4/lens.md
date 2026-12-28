# Wide-angle lens, 6 elements, 3.648 mm, f/1.8

- lens: US10203486B2/embodiment-4
- source: US10203486B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.648
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.648 mm at
f/1.8, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.07004023 | 2.058 | 1.544 / 55.96 | element 1, asphere |
| 2 | 3.896900639 | 5.781 | air | asphere |
| 3 | -25.71255236 | 12.374 | 1.643 / 22.47 | element 2, asphere |
| 4 | -36.40204832 | 0.533 | air | asphere |
| 5 | 24.28424239 | 3.718 | 1.515 / 56.55 | element 3, asphere |
| 6 | -8.206970254 | 1.285 | air | asphere |
| 7 | infinity | 0.593 | air | stop |
| 8 | 13.04415561 | 3.218 | 1.544 / 55.96 | element 4, asphere |
| 9 | -6.573676625 | 0.533 | air | asphere |
| 10 | -18.51981084 | 1.067 | 1.643 / 22.47 | element 5, asphere |
| 11 | 3.835952526 | 0.686 | air | asphere |
| 12 | 5.607313799 | 3.857 | 1.544 / 55.96 | element 6, asphere |
| 13 | -18.81189917 | 2.133 | air | asphere |
| 14 | infinity | 1.067 | 1.517 / 64.13 |  |
| 15 | infinity | 1.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -84.74711 | 1.047757E-05 | -1.208722E-07 | -4.31422E-10 |
| 2 | -0.5083724 | -6.054211E-04 | 8.785262E-06 | -2.152303E-07 |
| 3 | 5.615914 | -5.135931E-04 | -4.440524E-07 | 1.996535E-07 |
| 4 | -10.28164 | 3.48009E-04 | 2.294263E-05 | -4.385769E-07 |
| 5 | -26.61387 | 9.780979E-04 | 1.268309E-05 | -1.871171E-07 |
| 6 | -6.200252 | -5.372902E-04 | 1.821859E-05 | 1.48827E-07 |
| 8 | -13.76108 | 3.784874E-05 | -7.383853E-05 | 5.079148E-07 |
| 9 | -6.85713 | -2.169339E-03 | 5.051261E-05 | -2.852759E-07 |
| 10 | -71.19537 | -3.096646E-03 | 1.574437E-04 | -9.783587E-07 |
| 11 | -0.5402038 | -3.801643E-03 | 8.539867E-06 | -4.364404E-07 |
| 12 | -0.01186561 | -1.669871E-04 | -2.357106E-05 | 5.942806E-07 |
| 13 | -75.58545 | -1.252394E-03 | 1.398975E-04 | 5.564853E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.648 | mm | 0.0146 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.548 | mm | 0.0684 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -248.078 | mm | 1.98 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.363 | mm | 0.0989 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.501 | mm | 0.068 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.816 | mm | 0.0385 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.382 | mm | 0.0671 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
