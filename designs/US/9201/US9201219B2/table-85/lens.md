# Camera lens, 10 elements, 89.69 mm, f/2.88

- lens: US9201219B2/table-85
- source: US9201219B2
- example: Table 85, TABLE-US-00085 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.69
- f_number: 2.88
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.69 mm at f/2.88, with a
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
| 1 | 1983.218 | 2.1 | 1.7725 / 49.6 | element 1 |
| 2 | 41.543 | 12.48 | air |  |
| 3 | 63.357 | 6.97 | 1.834 / 37.3 | element 2 |
| 4 | -276.955 | 3.03 | air |  |
| 5 | 63.077 | 10 | 1.497 / 81.6 | element 3 |
| 6 | -101.306 | 6.01 | air |  |
| 7 | -95.007 | 1.5 | 1.6727 / 32.2 | element 4 |
| 8 | 119.475 | 6.09 | air |  |
| 9 | infinity | 6.98 | air | stop |
| 10 | -35.048 | 1.5 | 1.68893 / 31.2 | element 5 |
| 11 | -1097.973 | 7.49 | 1.497 / 81.6 | element 6 |
| 12 | -34.507 | 0.25 | air |  |
| 13 | 200.394 | 5.33 | 1.80139 / 45.5 | element 7 |
| 14 | -80.342 | 5.5 | air | asphere |
| 15 | -524.733 | 1.5 | 1.7433 / 49.2 | element 8 |
| 16 | 52.116 | 3.27 | air |  |
| 17 | 60.636 | 6.92 | 1.70154 / 41.2 | element 9 |
| 18 | -75.048 | 8.93 | air |  |
| 19 | -64.231 | 1.5 | 1.59551 / 39.2 | element 10 |
| 20 | 283.354 | 67.040501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.109E-06 | 4.896E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.69 | mm | 0.359 | printed | TABLE-US-00085 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.04 | mm | 0.268 | printed | TABLE-US-00085 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00085 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
