# Camera lens, 11 elements, 90.12 mm, f/2.85

- lens: US9201219B2/table-13
- source: US9201219B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.12
- f_number: 2.85
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and one aspheric surface. The focal length is 90.12 mm at f/2.85, with a
half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 313.004 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 42.89 | 11.7 | air |  |
| 3 | 56.534 | 7.54 | 1.8061 / 33.3 | element 2 |
| 4 | 1344.027 | 5.18 | air |  |
| 5 | 70.142 | 7.26 | 1.497 / 81.6 | element 3 |
| 6 | -126.482 | 7.85 | air |  |
| 7 | -253.61 | 1.45 | 1.6398 / 34.6 | element 4 |
| 8 | 33.519 | 4.75 | 1.80518 / 25.5 | element 5 |
| 9 | 74.839 | 6.13 | air |  |
| 10 | infinity | 6.64 | air | stop |
| 11 | -38.315 | 1.4 | 1.72825 / 28.3 | element 6 |
| 12 | 58.634 | 9.66 | 1.497 / 81.6 | element 7 |
| 13 | -35.914 | 0.75 | air |  |
| 14 | 58.416 | 7.25 | 1.8061 / 40.7 | element 8 |
| 15 | -183.734 | 5.68 | air | asphere |
| 16 | 2478.431 | 1.55 | 1.6398 / 34.6 | element 9 |
| 17 | 49.802 | 4.9 | air |  |
| 18 | 126.215 | 5.57 | 1.8061 / 33.3 | element 10 |
| 19 | -69.406 | 4.08 | air |  |
| 20 | -65.521 | 1.45 | 1.56883 / 56 | element 11 |
| 21 | 146.337 | 69.091167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | 0 | 1.173E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.12 | mm | 0.36 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 69.09 | mm | 0.276 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
