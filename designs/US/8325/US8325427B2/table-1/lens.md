# Zoom lens, 7 elements, 3.5 to 10 mm, f/1.9 to 3.2

- lens: US8325427B2/table-1
- source: US8325427B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 10
- f_number: 1.9 to 3.2
- half_field_deg: 58.4 to 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 3.5 to 10 mm at f/1.9 to 3.2, with a half
field of 58.4 to 19.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.9 | 58.4 | 13.647 | 7.837 | 3.802471 |
| 2 | 5.9 | 2.2 | 33.1 | 3.976 | 5.315 | 6.324213 |
| 3 | 10 | 3.2 | 19.4 | 0.994 | 1.007 | 10.63099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.312 | 1 | 1.788 / 47.5 | element 1 |
| 2 | 7.675 | 4.59 | air |  |
| 3 | -38.676 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 12.038 | 0.607 | air |  |
| 5 | 12.59 | 2.652 | 1.80518 / 25.5 | element 3 |
| 6 | 1010.743 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 17.929 | 1.52 | 1.7725 / 49.6 | element 4 |
| 9 | -38.828 | 0.1 | air |  |
| 10 | 7.264 | 3.105 | 1.54814 / 45.8 | element 5 |
| 11 | -17.611 | 3.8 | 1.84666 / 23.8 | element 6 |
| 12 | 6.274 | 1.651 | air |  |
| 13 | 8.897 | 2.529 | 1.7 / 54.2 | element 7, asphere |
| 14 | -26.122 | 1.26 | air | asphere |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0.516 | -1.547E-04 | 6.99E-06 | -1.918E-06 | 6.945E-08 | 5.57E-10 |
| 14 | 29.412 | 5.734E-04 | -1.424E-05 | 6.845E-06 | -7.4E-07 | 2.65E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.72 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.4 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.24 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.1 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.55 | mm | 0.0502 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.4 deg, position 3 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
