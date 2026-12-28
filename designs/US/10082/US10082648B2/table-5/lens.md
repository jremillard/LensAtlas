# Wide-angle lens, 6 elements, 6.26 mm, f/1.6

- lens: US10082648B2/table-5
- source: US10082648B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.26 mm at f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.91 | 4.123 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.86 | 3.109 | air | asphere |
| 3 | -11.725 | 3.5 | 1.8208 / 42.7 | element 2, asphere |
| 4 | -7.355 | -0.425 | air | asphere |
| 5 | infinity | 2.951 | air | stop |
| 6 | 17.159 | 2.352 | 1.55032 / 75.5 | element 3 |
| 7 | -19.003 | 1.61 | air |  |
| 8 | 75.691 | 1 | 1.92119 / 24 | element 4 |
| 9 | 6.818 | 3.602 | 1.7725 / 49.6 | element 5 |
| 10 | -16.803 | 0.307 | air |  |
| 11 | 6.239 | 2.48 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 8.264 | 3.16 | air | asphere |
| 13 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -7.68189E-04 | -2.77245E-05 | 9.23786E-07 | -7.66657E-09 |
| 2 | -1 | -1.49875E-03 | -8.09204E-05 | 1.7264E-07 | 5.18399E-07 |
| 3 | -1 | -1.72566E-03 | -1.07195E-04 | 2.37421E-06 | -3.39708E-07 |
| 4 | -1 | -8.83476E-04 | -7.55926E-06 | -2.28436E-06 | 1.33515E-07 |
| 11 | 0 | -4.13067E-04 | 2.47787E-05 | -1.66662E-06 | 3.17848E-08 |
| 12 | 0 | -8.9109E-04 | 5.73049E-05 | -3.97714E-06 | 9.353E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
