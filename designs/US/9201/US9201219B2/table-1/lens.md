# Camera lens, 11 elements, 90.84 mm, f/2.85

- lens: US9201219B2/table-1
- source: US9201219B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.84
- f_number: 2.85
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and one aspheric surface. The focal length is 90.84 mm at f/2.85, with a
half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 257.359 | 2 | 1.72916 / 54.7 | element 1 |
| 2 | 39.866 | 15.59 | air |  |
| 3 | 59.386 | 6.62 | 1.834 / 37.3 | element 2 |
| 4 | 469.064 | 4.67 | air |  |
| 5 | 73.257 | 11.52 | 1.48749 / 70.4 | element 3 |
| 6 | -101.758 | 6.38 | air |  |
| 7 | -386.499 | 1.45 | 1.6727 / 32.2 | element 4 |
| 8 | 34.721 | 4.58 | 1.84666 / 23.8 | element 5 |
| 9 | 74.798 | 6.13 | air |  |
| 10 | infinity | 6.23 | air | stop |
| 11 | -45.091 | 2 | 1.75211 / 25 | element 6 |
| 12 | 53.483 | 9.2 | 1.497 / 81.6 | element 7 |
| 13 | -43.476 | 2.9 | air |  |
| 14 | 53.289 | 6.2 | 1.8045 / 39.6 | element 8 |
| 15 | -139.359 | 5.68 | air | asphere |
| 16 | 917.77 | 1.5 | 1.6398 / 34.6 | element 9 |
| 17 | 42.729 | 5.22 | air |  |
| 18 | 120.465 | 5.6 | 1.80518 / 25.5 | element 10 |
| 19 | -70.785 | 4.17 | air |  |
| 20 | -78.286 | 1.45 | 1.72342 / 38 | element 11 |
| 21 | 144.24 | 66.647369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | 0 | 1.69E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.84 | mm | 0.363 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.65 | mm | 0.267 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.8 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
