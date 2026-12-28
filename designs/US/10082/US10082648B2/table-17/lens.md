# Wide-angle lens, 8 elements, 6.26 mm, f/1.6

- lens: US10082648B2/table-17
- source: US10082648B2
- example: Table 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 8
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

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 6.26 mm at f/1.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.26 | 4.07 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 3.081 | 3.579 | air | asphere |
| 3 | -10.417 | 2.36 | 1.91082 / 35.3 | element 2 |
| 4 | -9.252 | 0.571 | air |  |
| 5 | -5.782 | 2.066 | 1.55032 / 75.5 | element 3 |
| 6 | -8.688 | 0.05 | air |  |
| 7 | 53.769 | 3 | 1.55032 / 75.5 | element 4 |
| 8 | -9.907 | 0.85 | air |  |
| 9 | infinity | 4.441 | air | stop |
| 10 | 10.713 | 4.792 | 1.55032 / 75.5 | element 5 |
| 11 | -16.979 | 0.165 | air |  |
| 12 | -15.718 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 13.53 | 3.449 | 1.7725 / 49.6 | element 7 |
| 14 | -51.443 | 0.1 | air |  |
| 15 | 8.178 | 2.43 | 1.7725 / 49.6 | element 8 |
| 16 | 18.668 | 3.046 | air |  |
| 17 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -5.72301E-04 | -1.7882E-05 | 4.64073E-07 | -3.1669E-09 |
| 2 | -1 | -3.69277E-04 | -5.68434E-05 | 2.03815E-06 | 1.39353E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
