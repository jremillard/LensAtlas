# Camera lens, 10 elements, 89.19 mm, f/2.88

- lens: US9201219B2/table-25
- source: US9201219B2
- example: Table 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.19
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.19 mm at f/2.88, with a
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
| 1 | 461.94 | 2.5 | 1.72 / 50.3 | element 1 |
| 2 | 41.142 | 15.54 | air |  |
| 3 | 62 | 7.49 | 1.8061 / 33.3 | element 2 |
| 4 | 350.11 | 8 | air |  |
| 5 | 65.687 | 7.64 | 1.497 / 81.6 | element 3 |
| 6 | -107.896 | 10.82 | air |  |
| 7 | -358.74 | 2 | 1.8042 / 46.5 | element 4 |
| 8 | 141.717 | 5.31 | air |  |
| 9 | infinity | 8.04 | air | stop |
| 10 | -32.932 | 1.4 | 1.76182 / 26.6 | element 5 |
| 11 | infinity | 8.9 | 1.497 / 81.6 | element 6 |
| 12 | -33.21 | 1.75 | air |  |
| 13 | 65.433 | 7 | 1.80139 / 45.5 | element 7 |
| 14 | -144.406 | 5.68 | air | asphere |
| 15 | 114.273 | 1.5 | 1.7552 / 27.5 | element 8 |
| 16 | 47.735 | 5.7 | air |  |
| 17 | 80.998 | 5.75 | 1.80518 / 25.5 | element 9 |
| 18 | -92.183 | 4.5 | air |  |
| 19 | -72.327 | 1.45 | 1.72342 / 38 | element 10 |
| 20 | 74.154 | 66.769575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.55E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.19 | mm | 0.357 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.77 | mm | 0.267 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
