# Wide-angle lens, 12 elements, 4.28 mm, f/1.4

- lens: US9122040B2/table-10
- source: US9122040B2
- example: Table 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 1.4
- half_field_deg: 50.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RICOH IMAGING COMPANY, LTD. from the patent "Superwide-angle lens system". It
has 12 elements and 4 aspheric surfaces. The focal length is 4.28 mm at f/1.4, with a half field of
50.8 degrees.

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
- Half field: 50.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.139 | 2.747 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 10.844 | 9.343 | air | asphere |
| 3 | 41.777 | 2.5 | 1.83481 / 42.7 | element 2 |
| 4 | 7.598 | 2.147 | air |  |
| 5 | 28.684 | 3.662 | 1.7552 / 27.5 | element 3 |
| 6 | -10.352 | 1.2 | 1.618 / 63.4 | element 4 |
| 7 | 38.906 | 2.414 | air |  |
| 8 | -8.814 | 1.212 | 1.92286 / 20.9 | element 5 |
| 9 | -12.839 | 0.05 | air |  |
| 10 | 98.16 | 3.846 | 1.5168 / 64.2 | element 6 |
| 11 | -10.592 | 0.618 | air |  |
| 12 | 11.336 | 3.61 | 1.53172 / 48.8 | element 7 |
| 13 | -73.798 | 1.8 | air |  |
| 14 | infinity | 2.275 | air | stop |
| 15 | -10.617 | 0.8 | 1.68893 / 31.2 | element 8 |
| 16 | 6.92 | 2.98 | 1.497 / 81.6 | element 9 |
| 17 | -65.938 | 0.494 | air |  |
| 18 | 14.972 | 3.851 | 1.85135 / 40.1 | element 10, asphere |
| 19 | -12.112 | 0.8 | air | asphere |
| 20 | 27.352 | 0.8 | 1.90366 / 31.3 | element 11 |
| 21 | 6.804 | 3.835 | 1.48749 / 70.4 | element 12 |
| 22 | -34.388 | 3.5 | air |  |
| 23 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 24 | infinity | 2.519069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.934E-05 | -1.607E-07 | 3.717E-10 | 2.933E-13 |
| 2 | 0 | -2.946E-05 | -6.468E-08 | -5.532E-09 | 0 |
| 18 | 0 | -2.132E-04 | -3.463E-07 | 2.932E-08 | 0 |
| 19 | 0 | 1.445E-04 | -3.011E-06 | 3.533E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.52 | mm | 0.0101 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.8 deg | 5 | mm | 0.1 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
