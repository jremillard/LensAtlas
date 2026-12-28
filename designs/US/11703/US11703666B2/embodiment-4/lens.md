# Wide-angle lens, 6 elements, 5.331 mm, f/1.634

- lens: US11703666B2/embodiment-4
- source: US11703666B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.331
- f_number: 1.634
- half_field_deg: 59.13
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 4 aspheric surfaces. The focal length is 5.331 mm at f/1.63, with a half field of 59.13
degrees.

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
- Half field: 59.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.544 | 1.746 | 1.8478 / 40.12 | element 1, asphere |
| 2 | 4.572 | 4.619 | air | asphere |
| 3 | -38.415 | 4.8 | 1.8081 / 22.76 | element 2 |
| 4 | -15.244 | 0.15 | air |  |
| 5 | infinity | 5.093 | air | stop |
| 6 | 26.218 | 3.338 | 1.5925 / 66.92 | element 3, asphere |
| 7 | -11.179 | 0.981 | air | asphere |
| 8 | 16.438 | 4.8 | 1.7292 / 54.67 | element 4 |
| 9 | -10.241 | 0.7 | 1.7521 / 25.05 | element 5 |
| 10 | 9.551 | 1.718 | air |  |
| 11 | 9.856 | 4.8 | 1.618 / 63.41 | element 6 |
| 12 | -166.826 | 1.9 | air |  |
| 13 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 14 | infinity | 2.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0043221 | -1.2567E-03 | 4.627E-05 | -1.1569E-06 | 1.3316E-08 |
| 2 | -1.0609 | -8.0063E-04 | 8.8794E-05 | -2.804E-06 | 6.1943E-08 |
| 6 | 0 | -2.5227E-05 | -6.8084E-07 | -9.4821E-09 | 6.4165E-10 |
| 7 | 0 | 1.1878E-04 | 5.752E-07 | -3.7237E-08 | 8.4484E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3306 | mm | 0.0213 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.13 deg | 4.46 | mm | 0.0892 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
