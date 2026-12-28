# Camera lens, 10 elements, 89.49 mm, f/2.88

- lens: US9201219B2/table-41
- source: US9201219B2
- example: Table 41, TABLE-US-00041 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.49
- f_number: 2.88
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.49 mm at f/2.88, with a
half field of 21.3 degrees.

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
- Half field: 21.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6222.464 | 2.5 | 1.6968 / 55.5 | element 1 |
| 2 | 51.279 | 21.25 | air |  |
| 3 | 61.446 | 6.79 | 1.8042 / 46.5 | element 2 |
| 4 | 1046.985 | 4.3 | air |  |
| 5 | 78.658 | 5.79 | 1.59282 / 68.6 | element 3 |
| 6 | -476.802 | 13.17 | air |  |
| 7 | -270.658 | 2 | 1.58913 / 61.2 | element 4 |
| 8 | 99.474 | 5.71 | air |  |
| 9 | infinity | 6.25 | air | stop |
| 10 | -43.405 | 1.4 | 1.76182 / 26.6 | element 5 |
| 11 | 101.96 | 7.14 | 1.497 / 81.6 | element 6 |
| 12 | -43.751 | 0.25 | air |  |
| 13 | 67.056 | 5.29 | 1.8061 / 40.7 | element 7 |
| 14 | -135.096 | 5.68 | air | asphere |
| 15 | -192.704 | 1.5 | 1.56732 / 42.8 | element 8 |
| 16 | 63.121 | 5.76 | air |  |
| 17 | -310.957 | 4.62 | 1.8061 / 33.3 | element 9 |
| 18 | -51.98 | 4.29 | air |  |
| 19 | -47.283 | 1.45 | 1.51742 / 52.2 | element 10 |
| 20 | -116.387 | 71.591495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.612E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.49 | mm | 0.358 | printed | TABLE-US-00041 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 71.6 | mm | 0.286 | printed | TABLE-US-00041 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
