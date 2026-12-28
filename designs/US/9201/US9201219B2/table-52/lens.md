# Camera lens, 10 elements, 90.52 mm, f/2.88

- lens: US9201219B2/table-52
- source: US9201219B2
- example: Table 52, TABLE-US-00052 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.52
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.52 mm at f/2.88, with a
half field of 21.2 degrees.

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
- Half field: 21.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1977.151 | 2.5 | 1.744 / 44.9 | element 1 |
| 2 | 49.169 | 13.03 | air |  |
| 3 | 60.871 | 7.12 | 1.8045 / 39.6 | element 2 |
| 4 | 1681.316 | 4.89 | air |  |
| 5 | 66.12 | 10.98 | 1.48749 / 70.4 | element 3 |
| 6 | -118.685 | 8.95 | air |  |
| 7 | -67.315 | 1.8 | 1.56732 / 42.8 | element 4 |
| 8 | 197.923 | 3.79 | air |  |
| 9 | infinity | 6.54 | air | stop |
| 10 | -35.792 | 2 | 1.64769 / 33.8 | element 5 |
| 11 | 1710.229 | 7.52 | 1.497 / 81.6 | element 6 |
| 12 | -34.24 | 2.05 | air |  |
| 13 | 126.928 | 6 | 1.6935 / 53.2 | element 7 |
| 14 | -112.336 | 5.5 | air | asphere |
| 15 | 4344.585 | 1.65 | 1.54814 / 45.8 | element 8 |
| 16 | 85.211 | 2.94 | air |  |
| 17 | 116.847 | 3.62 | 1.834 / 37.3 | element 9 |
| 18 | -103.779 | 7.17 | air |  |
| 19 | -73.685 | 1.65 | 1.62004 / 36.3 | element 10 |
| 20 | 153.595 | 67.394384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.091E-06 | 3.256E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.52 | mm | 0.362 | printed | TABLE-US-00052 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.4 | mm | 0.27 | printed | TABLE-US-00052 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
