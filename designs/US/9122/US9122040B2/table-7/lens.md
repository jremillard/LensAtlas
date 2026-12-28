# Wide-angle lens, 11 elements, 4.4 mm, f/1.4

- lens: US9122040B2/table-7
- source: US9122040B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 11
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
has 11 elements and 4 aspheric surfaces. The focal length is 4.4 mm at f/1.4, with a half field of
50.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.063 | 2.507 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 13.747 | 5.014 | air | asphere |
| 3 | 18.645 | 1.8 | 1.7725 / 49.6 | element 2 |
| 4 | 11.252 | 4.203 | air |  |
| 5 | -202.176 | 1.4 | 1.618 / 63.4 | element 3 |
| 6 | 9.922 | 9.396 | air |  |
| 7 | 22.295 | 3.227 | 1.90366 / 31.3 | element 4 |
| 8 | -46.657 | 1.659 | air |  |
| 9 | -15.83 | 1.2 | 1.84666 / 23.8 | element 5 |
| 10 | -24.909 | 0.111 | air |  |
| 11 | 26.158 | 3.2 | 1.48749 / 70.4 | element 6 |
| 12 | -20.155 | 2 | air |  |
| 13 | infinity | 4.191 | air | stop |
| 14 | -9.64 | 0.8 | 1.6727 / 32.2 | element 7 |
| 15 | 8.529 | 3.642 | 1.497 / 81.6 | element 8 |
| 16 | -12.227 | 0.1 | air |  |
| 17 | 13.218 | 3.808 | 1.85135 / 40.1 | element 9, asphere |
| 18 | -21.329 | 0.8 | air | asphere |
| 19 | 26.725 | 0.8 | 1.90366 / 31.3 | element 10 |
| 20 | 7 | 3.651 | 1.48749 / 70.4 | element 11 |
| 21 | -45.945 | 4 | air |  |
| 22 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.006653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.835E-05 | -2.794E-07 | 4.034E-10 |
| 2 | 0 | 8.188E-05 | 2.279E-07 | -4.562E-09 |
| 17 | 0 | -1.464E-04 | -4.667E-07 | 0 |
| 18 | 0 | 3.429E-06 | -9.581E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.01 | mm | 0.00804 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.1 deg | 5 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
