# Camera lens, 20 elements, 72.1 mm, f/4.4

- lens: US11287620B2/table-37
- source: US11287620B2
- example: Table 37, TABLE-US-00037 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 4.4
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 20 elements and one aspheric surface. The focal length is 72.1 mm at f/4.4, with a
half field of 16.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.481 | 5 | 1.48749 / 70.2 | element 1 |
| 2 | -775.463 | 0.2 | air |  |
| 3 | 110.744 | 1.5 | 1.68376 / 37.6 | element 2 |
| 4 | 56.778 | 7.4 | 1.497 / 81.6 | element 3 |
| 5 | 644.825 | 2.95 | air |  |
| 6 | 89.5 | 1.2 | 1.8919 / 37.1 | element 4 |
| 7 | 39 | 6.5 | 1.6968 / 55.5 | element 5 |
| 8 | -368.248 | 2 | air |  |
| 9 | -237.67 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 27.086 | 2 | air |  |
| 11 | 28.096 | 2 | 1.84666 / 23.8 | element 7 |
| 12 | 46.99 | 16.46 | air |  |
| 13 | -99.422 | 1.2 | 1.618 / 63.4 | element 8 |
| 14 | 41.496 | 3.1 | 1.8 / 29.9 | element 9 |
| 15 | 483.673 | 2.32 | air |  |
| 16 | -46.483 | 1.2 | 1.6516 / 58.5 | element 10 |
| 17 | -1336.266 | 29.047 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 69.313 | 4.307 | 1.734 / 51.5 | element 11 |
| 20 | -98.42 | 0.2 | air |  |
| 21 | 58.658 | 5.891 | 1.497 / 81.6 | element 12 |
| 22 | -48.637 | 1.2 | 2.001 / 29.1 | element 13 |
| 23 | -871.247 | 4.818 | air |  |
| 24 | 49.679 | 4.1 | 1.51742 / 52.4 | element 14 |
| 25 | -75.433 | 1 | 1.90043 / 37.4 | element 15 |
| 26 | 93.084 | 1.5 | air |  |
| 27 | 56.247 | 4.5 | 1.58313 / 59.4 | element 16 |
| 28 | -68.418 | 15.173 | air | asphere |
| 29 | 245.133 | 2.3 | 1.85478 / 24.8 | element 17 |
| 30 | -40.455 | 1 | 1.804 / 46.5 | element 18 |
| 31 | 31.872 | 8.068 | air |  |
| 32 | 45.43 | 4.63 | 1.57099 / 50.8 | element 19 |
| 33 | -45.816 | 3.344 | air |  |
| 34 | -25.003 | 1.2 | 1.883 / 40.8 | element 20 |
| 35 | -97.584 | 36.884 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | 0.994252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 28 | 0 | 2.088E-06 | -1.121E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.87 | mm | 0.155 | printed | TABLE-US-00037 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.2 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
