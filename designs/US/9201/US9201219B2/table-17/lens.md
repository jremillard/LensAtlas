# Camera lens, 11 elements, 89.86 mm, f/2.87

- lens: US9201219B2/table-17
- source: US9201219B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.86
- f_number: 2.87
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and 2 aspheric surfaces. The focal length is 89.86 mm at f/2.87, with a
half field of 21.3 degrees.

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
- Half field: 21.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2254.961 | 2 | 1.6516 / 58.4 | element 1 |
| 2 | 42.516 | 15.53 | air |  |
| 3 | 52.658 | 8.5 | 1.72916 / 54.7 | element 2, asphere |
| 4 | -473.334 | 2.63 | air |  |
| 5 | 106.175 | 5.47 | 1.497 / 81.6 | element 3 |
| 6 | -198.05 | 8.69 | air |  |
| 7 | -238.065 | 1.45 | 1.59551 / 39.2 | element 4 |
| 8 | 34.324 | 4.41 | 1.80518 / 25.5 | element 5 |
| 9 | 67.445 | 6.9 | air |  |
| 10 | infinity | 6.25 | air | stop |
| 11 | -43.265 | 1.4 | 1.71736 / 29.5 | element 6 |
| 12 | 45.438 | 8.08 | 1.48749 / 70.4 | element 7 |
| 13 | -54.875 | 0.25 | air |  |
| 14 | 69.236 | 6.25 | 1.80139 / 45.5 | element 8 |
| 15 | -80.649 | 5.68 | air | asphere |
| 16 | infinity | 1.5 | 1.53172 / 48.8 | element 9 |
| 17 | 50.628 | 4.96 | air |  |
| 18 | 156.419 | 4.38 | 1.8061 / 33.3 | element 10 |
| 19 | -115.982 | 3 | air |  |
| 20 | -427.329 | 1.45 | 1.72342 / 38 | element 11 |
| 21 | 152.155 | 74.688874 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | -9.26E-08 |
| 15 | 0 | 1.535E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.86 | mm | 0.359 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 74.69 | mm | 0.299 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
