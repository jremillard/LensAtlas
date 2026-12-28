# Camera lens, 10 elements, 55 mm, f/2.9

- lens: US9001440B2/table-13
- source: US9001440B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 2.9
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and one aspheric surface. The focal length is 55 mm at f/2.9, with a half field of 21.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.299 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 27.396 | 2.86 | air |  |
| 3 | 34.199 | 5.93 | 1.816 / 46.6 | element 2 |
| 4 | -58.425 | 0.85 | air |  |
| 5 | 32.187 | 11.94 | 1.59282 / 68.6 | element 3 |
| 6 | -20.59 | 1.2 | 1.51823 / 59 | element 4 |
| 7 | 34.747 | 4 | air |  |
| 8 | infinity | 2.17 | air | stop |
| 9 | -18.484 | 1.2 | 1.6727 / 32.2 | element 5 |
| 10 | 50.94 | 3.85 | 1.497 / 81.6 | element 6 |
| 11 | -40.406 | 0.2 | air |  |
| 12 | 125.989 | 3.33 | 1.7725 / 49.6 | element 7 |
| 13 | -27.185 | 2.8 | air | asphere |
| 14 | 149.524 | 1.2 | 1.48749 / 70.4 | element 8 |
| 15 | 34.408 | 4.98 | air |  |
| 16 | -207.621 | 3.73 | 1.80518 / 25.5 | element 9 |
| 17 | -31.184 | 1.34 | air |  |
| 18 | -27.722 | 1.2 | 1.80518 / 25.5 | element 10 |
| 19 | -78.969 | 36.004171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | 8.295E-06 | 1.541E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36 | mm | 0.144 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
