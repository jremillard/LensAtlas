# Wide-angle lens, 12 elements, 25.69 mm, f/4.1

- lens: US8422143B2/embodiment-1
- source: US8422143B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.69
- f_number: 4.1
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Retrofocus wide-angle lens
system and optical instrument provided with the same". It has 12 elements and 3 aspheric surfaces.
The focal length is 25.69 mm at f/4.1, with a half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.423 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 30.589 | 11 | air |  |
| 3 | 56.395 | 7 | 1.73077 / 40.5 | element 2, asphere |
| 4 | 27.48 | 16.17 | air | asphere |
| 5 | -112.052 | 2.5 | 1.618 / 63.4 | element 3 |
| 6 | 44.248 | 5.16 | air |  |
| 7 | 60.515 | 11.92 | 1.744 / 44.9 | element 4 |
| 8 | -39.126 | 2.5 | 1.83481 / 42.7 | element 5 |
| 9 | -109.767 | 5 | air |  |
| 10 | infinity | 3 | 1.5168 / 64.2 |  |
| 11 | infinity | 19.37 | air |  |
| 12 | 55.742 | 6 | 1.64769 / 33.8 | element 6 |
| 13 | -25.052 | 1.2 | 1.7725 / 49.6 | element 7 |
| 14 | -173.995 | 3.2 | air |  |
| 15 | infinity | 9.38 | air | stop |
| 16 | 29.809 | 7.4 | 1.497 / 81.6 | element 8 |
| 17 | -121.824 | 1.2 | 1.8061 / 33.3 | element 9 |
| 18 | 22.145 | 9 | 1.48749 / 70.4 | element 10 |
| 19 | -35.199 | 1.3 | air |  |
| 20 | -651.902 | 1.2 | 1.83481 / 42.7 | element 11 |
| 21 | 30.413 | 7.4 | 1.58913 / 61.2 | element 12 |
| 22 | -100.773 | 62.007502 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.088E-05 | -4.936E-09 | 1.22E-12 |
| 4 | 0 | 7.529E-06 | -2.475E-09 | -3.269E-11 |
| 22 | 0 | 5.796E-06 | 2.608E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.69 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 62.01 | mm | 0.248 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.7 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
