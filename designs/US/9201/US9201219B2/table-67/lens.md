# Camera lens, 10 elements, 90.14 mm, f/2.88

- lens: US9201219B2/table-67
- source: US9201219B2
- example: Table 67, TABLE-US-00067 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.14
- f_number: 2.88
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.14 mm at f/2.88, with a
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
| 1 | 2000 | 2.5 | 1.7725 / 49.6 | element 1 |
| 2 | 45.692 | 11.54 | air |  |
| 3 | 59.646 | 7.49 | 1.72342 / 38 | element 2 |
| 4 | -677.375 | 3.02 | air |  |
| 5 | 61.512 | 11 | 1.497 / 81.6 | element 3 |
| 6 | -123.115 | 9.62 | air |  |
| 7 | -102.04 | 1.8 | 1.56732 / 42.8 | element 4 |
| 8 | 114.686 | 4.26 | air |  |
| 9 | infinity | 7.43 | air | stop |
| 10 | -32.034 | 2 | 1.71736 / 29.5 | element 5 |
| 11 | 362.902 | 8.64 | 1.497 / 81.6 | element 6 |
| 12 | -32.023 | 0.25 | air |  |
| 13 | 78.013 | 5.85 | 1.80139 / 45.5 | element 7 |
| 14 | -125.242 | 5.5 | air | asphere |
| 15 | 300.258 | 1.65 | 1.72825 / 28.3 | element 8 |
| 16 | 59.337 | 3.91 | air |  |
| 17 | 117.738 | 5.3 | 1.84666 / 23.8 | element 9 |
| 18 | -79.123 | 5.28 | air |  |
| 19 | -64.463 | 1.65 | 1.69895 / 30 | element 10 |
| 20 | 163.152 | 68.824788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.246E-06 | 7.829E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.14 | mm | 0.361 | printed | TABLE-US-00067 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.83 | mm | 0.275 | printed | TABLE-US-00067 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00067 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
