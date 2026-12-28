# Camera lens, 10 elements, 90.38 mm, f/2.88

- lens: US9201219B2/table-55
- source: US9201219B2
- example: Table 55, TABLE-US-00055 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.38
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.38 mm at f/2.88, with a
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
| 1 | 2000 | 2.5 | 1.7433 / 49.2 | element 1 |
| 2 | 46.299 | 13.572 | air |  |
| 3 | 62.822 | 7.666 | 1.834 / 37.3 | element 2 |
| 4 | -1465.488 | 3.02 | air |  |
| 5 | 71.409 | 7.181 | 1.497 / 81.6 | element 3 |
| 6 | -125.149 | 8.61 | air |  |
| 7 | -96.328 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 188.921 | 3.791 | air |  |
| 9 | infinity | 6.967 | air | stop |
| 10 | -34.872 | 2 | 1.62004 / 36.3 | element 5 |
| 11 | 204.907 | 8.635 | 1.497 / 81.6 | element 6 |
| 12 | -34.89 | 2.581 | air |  |
| 13 | 141.154 | 4.958 | 1.6935 / 53.2 | element 7 |
| 14 | -104.307 | 9.26 | air | asphere |
| 15 | -560.621 | 1.65 | 1.58144 / 40.9 | element 8 |
| 16 | 82.691 | 3.097 | air |  |
| 17 | 124.997 | 5.295 | 1.8061 / 33.3 | element 9 |
| 18 | -75.92 | 5.914 | air |  |
| 19 | -59.08 | 1.65 | 1.6398 / 34.6 | element 10 |
| 20 | 251.608 | 67.441787 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.048E-06 | 3.393E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.38 | mm | 0.362 | printed | TABLE-US-00055 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.44 | mm | 0.27 | printed | TABLE-US-00055 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00055 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
