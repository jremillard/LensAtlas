# Wide-angle lens, 13 elements, 26.75 mm, f/4.1

- lens: US8422143B2/embodiment-3
- source: US8422143B2
- example: Numerical Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.75
- f_number: 4.1
- half_field_deg: 47.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Retrofocus wide-angle lens
system and optical instrument provided with the same". It has 13 elements and 3 aspheric surfaces.
The focal length is 26.75 mm at f/4.1, with a half field of 47.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.954 | 2.5 | 1.7725 / 49.6 | element 1 |
| 2 | 21.336 | 6.76 | air |  |
| 3 | 35.596 | 2.5 | 1.8042 / 46.5 | element 2 |
| 4 | 27.789 | 0.2 | 1.52972 / 42.7 | element 3 |
| 5 | 25.145 | 5.34 | air | asphere |
| 6 | 85.493 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 27.446 | 5.87 | air |  |
| 8 | -252.845 | 4.89 | 1.60342 / 38 | element 5 |
| 9 | -54.581 | 1.5 | 1.58913 / 61.2 | element 6 |
| 10 | -200.39 | 3 | air |  |
| 11 | -78.777 | 5 | 1.58913 / 61.2 | element 7, asphere |
| 12 | -35.5 | 8 | air |  |
| 13 | infinity | 4 | 1.744 / 44.9 |  |
| 14 | infinity | 10 | air |  |
| 15 | 38.468 | 3 | 1.62004 / 36.3 | element 8 |
| 16 | 360.226 | 5 | air |  |
| 17 | infinity | 12.87 | air | stop |
| 18 | 134.338 | 10 | 1.4586 / 90.2 | element 9 |
| 19 | -22.362 | 1.5 | 1.8042 / 46.5 | element 10 |
| 20 | -324.793 | 1.35 | air |  |
| 21 | 37.789 | 6.25 | 1.4586 / 90.2 | element 11 |
| 22 | -37.117 | 1.11 | air |  |
| 23 | -80.507 | 1.5 | 1.8042 / 46.5 | element 12 |
| 24 | 21.927 | 9.19 | 1.58913 / 61.2 | element 13 |
| 25 | -37.401 | 62.106113 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.564E-06 | -6.393E-09 | 1.878E-11 |
| 11 | 0 | 4.258E-06 | 1.265E-08 | 2.096E-11 |
| 25 | 0 | 6.469E-06 | 3.383E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.75 | mm | 0.107 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 62.11 | mm | 0.248 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.1 deg | 27.6 | mm | 0.552 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
