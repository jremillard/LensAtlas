# Wide-angle lens, 5 elements, 3.883 mm, f/2

- lens: US10191251B2/table-4
- source: US10191251B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.883
- f_number: 2
- half_field_deg: 52.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens". It has 5 elements and 8
aspheric surfaces. The focal length is 3.883 mm at f/2, with a half field of 52.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 52.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.344 | 0.812 | 1.53 / 55.75 | element 1, asphere |
| 2 | 3.115 | 2.286 | air | asphere |
| 3 | -8.348 | 3.334 | 1.64 / 23.97 | element 2, asphere |
| 4 | -6.844 | 2.409 | air | asphere |
| 5 | infinity | 1.313 | air | stop |
| 6 | 5.359 | 1.913 | 1.44 / 94.95 | element 3 |
| 7 | -9.623 | 2.47 | air |  |
| 8 | -12.556 | 0.3 | 1.64 / 23.97 | element 4, asphere |
| 9 | 8.089 | 0.377 | air | asphere |
| 10 | 6.837 | 1.635 | 1.53 / 55.75 | element 5, asphere |
| 11 | -5.959 | 5.992 | air | asphere |
| 12 | infinity | 0.61 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.658E-03 | -7.884E-05 | 3.126E-06 | -5.407E-08 |
| 2 | 0 | -6.32E-04 | -8.546E-05 | -5.632E-06 | -1.236E-06 |
| 3 | 0 | -2.464E-03 | 4.376E-05 | -6.879E-06 | 1.078E-06 |
| 4 | 0 | -3.682E-04 | 1.835E-05 | 3.135E-06 | -1.587E-07 |
| 8 | 16.92 | -3.103E-03 | 0 | 0 | 0 |
| 9 | -7.793 | -3.109E-03 | 4.067E-04 | 0 | 0 |
| 10 | -4.575 | -4.439E-03 | 2.971E-04 | -1.504E-05 | 7.472E-07 |
| 11 | 2.006 | -3.899E-04 | -1.406E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.883 | mm | 0.09 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.535 for 1.53 /
  55.75, 1.635 for 1.64 / 23.97 the focal length is 3.891 mm and the rays meet; with the printed
  ones it is 3.968 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
