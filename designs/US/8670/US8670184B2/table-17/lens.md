# Zoom lens, 5 elements, 4.8 to 27.82 mm, f/3.8 to 6.6

- lens: US8670184B2/table-17
- source: US8670184B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 27.82
- f_number: 3.8 to 6.6
- half_field_deg: 39.5 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
provided with the same". It has 5 elements and 8 aspheric surfaces. The focal length is 4.8 to 27.82
mm at f/3.8 to 6.6, with a half field of 39.5 to 7.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.8 | 39.5 | 20.154 | 3.013 | 3.622 | 0.590503 |
| 2 | 12 | 6.1 | 17.9 | 5.966 | 11.269 | 3.396 | 0.593203 |
| 3 | 27.82 | 6.6 | 7.9 | 0.67 | 28.488 | 2.63 | 0.605394 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.49 | 0.65 | 1.72916 / 54.7 | element 1 |
| 2 | 7.232 | 2.049 | air |  |
| 3 | 15.956 | 2 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 63.854 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.819 | 2.102 | 1.4971 / 81.6 | element 3, asphere |
| 7 | -10.311 | 0.05 | air | asphere |
| 8 | 7.235 | 2.38 | 1.63548 / 23.9 | element 4, asphere |
| 9 | 3.152 | d9 | air | asphere |
| 10 | 36.128 | 1.98 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -15.359 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.56 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.607E-05 | -8.442E-06 | 3.249E-07 | -1.153E-09 |
| 4 | 0 | -3.042E-04 | -8.167E-06 | 3.862E-07 | -5.089E-09 |
| 6 | 1.092 | -7.932E-04 | -2.081E-05 | -5.266E-06 | 0 |
| 7 | 0 | 3.055E-03 | -3.256E-04 | 1.35E-05 | 0 |
| 8 | 0 | 1.693E-06 | -7.292E-05 | -1.479E-05 | 1.27E-06 |
| 9 | 0.329 | -6.316E-03 | 3.471E-04 | -1.236E-04 | -1.49E-06 |
| 10 | 0 | 3.7E-04 | 4.559E-06 | -3.505E-07 | 1.265E-08 |
| 11 | 0 | 5.907E-04 | 2.195E-06 | -4.946E-07 | 1.702E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.5 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.9 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 27.82 | mm | 0.111 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0139 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.9 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 0.605394): printed fB 0.59, the table gives a paraxial focus
  of 0.605.
