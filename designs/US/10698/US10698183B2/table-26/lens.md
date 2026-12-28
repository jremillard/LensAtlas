# Wide-angle lens, 7 elements, 5.8 mm, f/1.46

- lens: US10698183B2/table-26
- source: US10698183B2
- example: Table 26, TABLE-US-00026 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 1.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.8 mm at f/1.46, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.347 | 2.641 | 1.834 / 37.3 | element 1, asphere |
| 2 | 2.856 | 3.065 | air | asphere |
| 3 | -6.099 | 0.623 | 1.5168 / 64.2 | element 2 |
| 4 | 271.233 | 2.8 | 2.0509 / 26.9 | element 3 |
| 5 | -10.807 | -0.327 | air |  |
| 6 | infinity | 3.702 | air | stop |
| 7 | infinity | -0.45 | air |  |
| 8 | 10.36 | 3.696 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -10.409 | 0.1 | air | asphere |
| 10 | 30.509 | 0.8 | 1.98613 / 16.5 | element 5 |
| 11 | 10.406 | 3.405 | 1.4971 / 81.6 | element 6 |
| 12 | -11.97 | 2.945 | air |  |
| 13 | 13.099 | 2.5 | 1.8061 / 40.7 | element 7, asphere |
| 14 | 26.164 | 3.555 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5 | 6.74445E-04 | -1.28478E-04 | 5.10609E-06 | -8.99112E-08 | 6.18296E-10 |
| 2 | -1 | -2.07452E-03 | -1.84053E-04 | 2.48768E-05 | -1.15022E-06 | 3.7656E-08 |
| 8 | 0 | -3.62987E-04 | -8.25603E-06 | 2.16149E-06 | -1.63625E-07 | 4.38518E-09 |
| 9 | 0 | 2.98836E-04 | -4.86348E-07 | 4.51737E-07 | -3.74857E-08 | 1.02332E-09 |
| 13 | 0 | -2.24343E-04 | 7.92834E-06 | -9.21417E-07 | 2.42845E-08 | -5.14834E-10 |
| 14 | 0 | -9.4474E-04 | 3.10349E-05 | -2.0679E-06 | 5.09236E-08 | -5.82178E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
