# Zoom lens, 7 elements, 5.14 to 14.66 mm, f/2.8 to 4.6

- lens: US8824059B2/table-17
- source: US8824059B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.66
- f_number: 2.8 to 4.6
- half_field_deg: 45.9 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.66 mm at f/2.8 to 4.6, with a half field of 45.9 to 17.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 45.9 | 4.804 | 21.942 | 8.092 | 0.528961 |
| 2 | 10.01 | 3.7 | 25.4 | 3.73 | 5.943 | 13.784 | 0.527764 |
| 3 | 14.66 | 4.6 | 17.8 | 3.467 | 0.915 | 19.093 | 0.529208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.182 | 1.1 | 1.804 / 46.6 | element 1 |
| 2 | 10.719 | 4.324 | air | asphere |
| 3 | 68.345 | 1.2 | 1.7725 / 42.8 | element 2 |
| 4 | 10 | d4 | air |  |
| 5 | 17.611 | 2.618 | 1.84666 / 23.8 | element 3 |
| 6 | 99.577 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.086 | 5.452 | 1.51103 / 78.7 | element 4, asphere |
| 9 | -22.847 | 0.224 | air | asphere |
| 10 | 17.191 | 2.03 | 1.497 / 81.6 | element 5 |
| 11 | -15.017 | 2.02 | 1.834 / 37.3 | element 6 |
| 12 | 6.41 | 0.748 | air |  |
| 13 | 9.558 | 2.296 | 1.552 / 65.6 | element 7, asphere |
| 14 | -18.873 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.322E-04 | -2.369E-07 | -9.911E-09 |
| 8 | 0 | -1.055E-04 | -2.717E-06 | 0 |
| 9 | 0 | 6.189E-04 | -1.329E-05 | 3.035E-07 |
| 13 | 0 | 1.117E-03 | -1.573E-05 | 0 |
| 14 | 0 | 7.728E-04 | 1.441E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.9 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.4 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 14.66 | mm | 0.0586 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00733 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.8 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
