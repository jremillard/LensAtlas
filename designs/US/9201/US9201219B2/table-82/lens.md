# Camera lens, 10 elements, 89.46 mm, f/2.88

- lens: US9201219B2/table-82
- source: US9201219B2
- example: Table 82, TABLE-US-00082 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.46
- f_number: 2.88
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.46 mm at f/2.88, with a
half field of 21.4 degrees.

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
- Half field: 21.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1990.687 | 2.1 | 1.72916 / 54.7 | element 1 |
| 2 | 40.648 | 12.41 | air |  |
| 3 | 58.457 | 6.86 | 1.8045 / 39.6 | element 2 |
| 4 | -340.254 | 3.03 | air |  |
| 5 | 72.046 | 10 | 1.497 / 81.6 | element 3 |
| 6 | -97.152 | 6.01 | air |  |
| 7 | -79.731 | 2 | 1.6398 / 34.6 | element 4 |
| 8 | 190.437 | 5.09 | air |  |
| 9 | infinity | 6.19 | air | stop |
| 10 | -41.845 | 2 | 1.7552 / 27.5 | element 5 |
| 11 | infinity | 7.12 | 1.497 / 81.6 | element 6 |
| 12 | -39.128 | 0.74 | air |  |
| 13 | 267.35 | 5.34 | 1.80101 / 40.9 | element 7 |
| 14 | -74.918 | 5.5 | air | asphere |
| 15 | -247.967 | 2 | 1.744 / 44.9 | element 8 |
| 16 | 53.884 | 3.85 | air |  |
| 17 | 67.09 | 6.61 | 1.8045 / 39.6 | element 9 |
| 18 | -74.942 | 7.78 | air |  |
| 19 | -66.282 | 1.5 | 1.60342 / 38 | element 10 |
| 20 | 256.52 | 68.268393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.13E-06 | 6.034E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.46 | mm | 0.358 | printed | TABLE-US-00082 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.27 | mm | 0.273 | printed | TABLE-US-00082 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.4 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00082 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
