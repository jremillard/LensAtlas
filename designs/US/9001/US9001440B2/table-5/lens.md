# Camera lens, 10 elements, 57.3 mm, f/2.9

- lens: US9001440B2/table-5
- source: US9001440B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.3
- f_number: 2.9
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 57.3 mm at f/2.9, with a half field of 21
degrees.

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
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -617.864 | 1.3 | 1.72 / 46 | element 1 |
| 2 | 27.595 | 2.81 | air |  |
| 3 | 27.544 | 6.02 | 1.7725 / 49.6 | element 2 |
| 4 | -90.28 | 0.23 | air |  |
| 5 | 25.506 | 3.9 | 1.8042 / 46.5 | element 3 |
| 6 | 77.524 | 0.8 | air |  |
| 7 | 1665.406 | 1.2 | 1.54072 / 47.2 | element 4 |
| 8 | 19.968 | 3.4 | air |  |
| 9 | infinity | 3 | air | stop |
| 10 | -24.803 | 1.2 | 1.56732 / 42.8 | element 5 |
| 11 | 22.251 | 4.33 | 1.497 / 81.6 | element 6 |
| 12 | -170.272 | 0.2 | air |  |
| 13 | 43.161 | 4.59 | 1.55332 / 71.7 | element 7 |
| 14 | -29.414 | 3.02 | air | asphere |
| 15 | -210.171 | 1.2 | 1.55332 / 71.7 | element 8, asphere |
| 16 | 34.532 | 5.92 | air |  |
| 17 | 67.511 | 5.06 | 1.8042 / 46.5 | element 9 |
| 18 | -48.991 | 0.85 | air |  |
| 19 | -42.109 | 1.2 | 1.69895 / 30 | element 10 |
| 20 | -142.815 | 39.812348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.311E-05 | 2.122E-08 |
| 15 | 0 | 2.714E-06 | 1.18E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.3 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.81 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.0 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
