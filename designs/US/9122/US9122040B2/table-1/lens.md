# Wide-angle lens, 12 elements, 4.4 mm, f/1.4

- lens: US9122040B2/table-1
- source: US9122040B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 1.4
- half_field_deg: 50.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RICOH IMAGING COMPANY, LTD. from the patent "Superwide-angle lens system". It
has 12 elements and 4 aspheric surfaces. The focal length is 4.4 mm at f/1.4, with a half field of
50.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.831 | 3 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 14.514 | 6.441 | air | asphere |
| 3 | 49.084 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 9.668 | 2.5 | air |  |
| 5 | 26.565 | 1.4 | 1.7725 / 49.6 | element 3 |
| 6 | 9.84 | 6.749 | air |  |
| 7 | 2347.999 | 1.694 | 1.51742 / 52.2 | element 4 |
| 8 | 16.068 | 3.742 | 1.8061 / 33.3 | element 5 |
| 9 | 553.547 | 0.02 | air |  |
| 10 | 29.029 | 2.155 | 1.755 / 52.3 | element 6 |
| 11 | 608.326 | 0.1 | air |  |
| 12 | 18.073 | 2.968 | 1.48749 / 70.4 | element 7 |
| 13 | -44.066 | 2.869 | air |  |
| 14 | infinity | 3.581 | air | stop |
| 15 | -11.026 | 0.8 | 1.74077 / 27.8 | element 8 |
| 16 | 20.852 | 2.796 | 1.497 / 81.6 | element 9 |
| 17 | -12.164 | 0.1 | air |  |
| 18 | 12.234 | 3.43 | 1.85135 / 40.1 | element 10, asphere |
| 19 | -24.722 | 1.455 | air | asphere |
| 20 | 145.412 | 0.8 | 1.90366 / 31.3 | element 11 |
| 21 | 6.87 | 3.92 | 1.58913 / 61.2 | element 12 |
| 22 | -21.184 | 3.419 | air |  |
| 23 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 24 | infinity | 2.549759 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.729E-05 | -2.347E-07 | 3.8E-10 |
| 2 | 0 | 9.764E-05 | 5.34E-08 | -3.798E-09 |
| 18 | 0 | -9.27E-05 | 8.367E-07 | 0 |
| 19 | 0 | 1.505E-04 | 1.694E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.55 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.1 deg | 5 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
