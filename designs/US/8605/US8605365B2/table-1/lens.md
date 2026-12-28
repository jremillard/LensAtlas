# Zoom lens, 8 elements, 2.7 to 7.95 mm, f/1.34 to 2.23

- lens: US8605365B2/table-1
- source: US8605365B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.7 to 7.95
- f_number: 1.34 to 2.23
- half_field_deg: 64.6 to 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 2.7 to 7.95 mm at f/1.34 to 2.23, with a half
field of 64.6 to 21.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.7 | 1.34 | 64.6 | 17.854 | 9.127 | 5.308378 |
| 2 | 7.95 | 2.23 | 21.5 | 2.641 | 1.46 | 12.975834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.143 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 10.087 | 3.644 | air |  |
| 3 | 31.282 | 0.9 | 1.801 / 35 | element 2 |
| 4 | 7.753 | 5.174 | air |  |
| 5 | -15.674 | 1.143 | 1.48749 / 70.2 | element 3 |
| 6 | 14.423 | 2.79 | 1.84666 / 23.8 | element 4 |
| 7 | -590.171 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 8.751 | 3.3 | 1.618 / 63.4 | element 5 |
| 10 | 17.702 | 0.3 | air |  |
| 11 | 12.445 | 3.5 | 1.58636 / 60.9 | element 6, asphere |
| 12 | -17.936 | 0.5 | air | asphere |
| 13 | -96.517 | 0.9 | 1.7552 / 27.5 | element 7 |
| 14 | 6.544 | 5 | 1.48749 / 70.2 | element 8 |
| 15 | -13.706 | 1 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.635E-04 | -1.173E-06 | -1.748E-08 | 4.079E-09 |
| 12 | 0 | 3.33E-04 | 3.415E-06 | -2.685E-07 | 1.372E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.31 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.6 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.97 | mm | 0.0519 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.5 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.99897), `ih_2` (calculated 3.00042): the printed height
  may be that of the image sensor, or a rounded field angle.
