# Camera lens, 10 elements, 89.97 mm, f/2.88

- lens: US9201219B2/table-29
- source: US9201219B2
- example: Table 29, TABLE-US-00029 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.97
- f_number: 2.88
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.97 mm at f/2.88, with a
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
| 1 | 1693.954 | 2.5 | 1.65844 / 50.8 | element 1 |
| 2 | 41.055 | 13.16 | air |  |
| 3 | 56.198 | 7.49 | 1.8061 / 33.3 | element 2 |
| 4 | 341.413 | 7 | air |  |
| 5 | 68.292 | 7.64 | 1.497 / 81.6 | element 3 |
| 6 | -117.375 | 9.23 | air |  |
| 7 | -333.385 | 2 | 1.7725 / 49.6 | element 4 |
| 8 | 135.704 | 5.32 | air |  |
| 9 | infinity | 7.35 | air | stop |
| 10 | -35.492 | 1.4 | 1.74077 / 27.8 | element 5 |
| 11 | 168.532 | 8.9 | 1.497 / 81.6 | element 6 |
| 12 | -34.595 | 3.34 | air |  |
| 13 | 58.068 | 6 | 1.80139 / 45.5 | element 7 |
| 14 | -199.754 | 5.68 | air | asphere |
| 15 | 113.267 | 1.5 | 1.7552 / 27.5 | element 8 |
| 16 | 45.735 | 5.96 | air |  |
| 17 | 104.425 | 5.27 | 1.80518 / 25.5 | element 9 |
| 18 | -105.748 | 4.31 | air |  |
| 19 | -86.718 | 1.45 | 1.54814 / 45.8 | element 10 |
| 20 | 67.844 | 66.7564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.564E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.97 | mm | 0.36 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.76 | mm | 0.267 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
