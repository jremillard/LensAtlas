# Wide-angle lens, 6 elements, 6.38 mm, f/1.6

- lens: US10082648B2/table-49
- source: US10082648B2
- example: Table 49, TABLE-US-00049 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.38
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.38 mm at f/1.6, with a half field of 50 degrees.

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
| 1 | 4.7 | 3.2 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.239 | 2.709 | air | asphere |
| 3 | -6.726 | 1.85 | 1.8208 / 42.7 | element 2, asphere |
| 4 | -6.702 | -0.304 | air | asphere |
| 5 | infinity | 2.427 | air | stop |
| 6 | 20.061 | 3.286 | 1.55032 / 75.5 | element 3 |
| 7 | -8.185 | 0.1 | air |  |
| 8 | 9.794 | 3.852 | 1.65844 / 50.9 | element 4 |
| 9 | -9.794 | 0.7 | 1.94595 / 18 | element 5 |
| 10 | -855.909 | 0.359 | air |  |
| 11 | 13.728 | 1.743 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 61.506 | 3.633 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.75814E-04 | -4.78259E-04 | -1.73307E-05 | -5.70212E-06 | 4.02511E-07 | -1.01861E-08 | 9.41926E-11 |
| 2 | -1 | 0 | -1.45649E-03 | 1.00529E-03 | -5.02109E-04 | 9.37772E-05 | -7.33965E-06 | 2.0337E-07 |
| 3 | -1 | 0 | -3.04409E-03 | 2.82701E-04 | -1.20934E-04 | 2.02118E-05 | -1.31318E-06 | 0 |
| 4 | -1 | 0 | -1.69283E-03 | 2.58587E-04 | -9.22176E-05 | 1.5089E-05 | -9.29631E-07 | 0 |
| 11 | 0 | 0 | -1.15075E-03 | 1.08111E-04 | -5.85477E-06 | 1.12073E-07 | 0 | 0 |
| 12 | 0 | 0 | -2.19775E-03 | 2.12333E-04 | -9.74758E-06 | 1.73312E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.38 | mm | 0.0255 | printed | TABLE-US-00049 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
