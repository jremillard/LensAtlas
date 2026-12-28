# Camera lens, 10 elements, 90.25 mm, f/2.88

- lens: US9201219B2/table-73
- source: US9201219B2
- example: Table 73, TABLE-US-00073 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.25
- f_number: 2.88
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.25 mm at f/2.88, with a
half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1989.085 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 44.288 | 11.69 | air |  |
| 3 | 56.012 | 7.23 | 1.8045 / 39.6 | element 2 |
| 4 | 1118.068 | 3.5 | air |  |
| 5 | 69.627 | 6.74 | 1.48749 / 70.4 | element 3 |
| 6 | -121 | 6.19 | air |  |
| 7 | -146.248 | 1.8 | 1.56732 / 42.8 | element 4 |
| 8 | 118.599 | 5.86 | air |  |
| 9 | infinity | 11.87 | air | stop |
| 10 | -33.941 | 2 | 1.68893 / 31.2 | element 5 |
| 11 | 99.993 | 9.62 | 1.497 / 81.6 | element 6 |
| 12 | -33.716 | 0.25 | air |  |
| 13 | 51.385 | 6.28 | 1.75501 / 51.2 | element 7 |
| 14 | -227.297 | 5.5 | air | asphere |
| 15 | 277.107 | 1.65 | 1.72342 / 38 | element 8 |
| 16 | 45.41 | 4.94 | air |  |
| 17 | 123.939 | 5.3 | 1.80518 / 25.5 | element 9 |
| 18 | -71.332 | 5.27 | air |  |
| 19 | -72.121 | 1.65 | 1.6727 / 32.2 | element 10 |
| 20 | 141.151 | 68.017127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.793E-06 | -1.276E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.25 | mm | 0.361 | printed | TABLE-US-00073 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.02 | mm | 0.272 | printed | TABLE-US-00073 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00073 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
