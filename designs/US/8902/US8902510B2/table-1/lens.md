# Zoom lens, 9 elements, 5.14 to 14.83 mm, f/2.8 to 4.6

- lens: US8902510B2/table-1
- source: US8902510B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.83
- f_number: 2.8 to 4.6
- half_field_deg: 46.1 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.83 mm at f/2.8 to 4.6, with a half field of 46.1 to 17.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46.1 | 21.817 | 9.026 | 0.529799 |
| 2 | 10.01 | 3.7 | 25.4 | 6.354 | 14.577 | 0.528885 |
| 3 | 14.83 | 4.6 | 17.5 | 1.049 | 20.071 | 0.528211 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.218 | 1.637 | 1.6968 / 55.5 | element 1 |
| 2 | 13.873 | 0.177 | 1.52972 / 42.7 | element 2 |
| 3 | 12.067 | 1 | air | asphere |
| 4 | 16.556 | 1.2 | 1.7725 / 49.6 | element 3 |
| 5 | 8.739 | 3.611 | air |  |
| 6 | 520.355 | 1.2 | 1.77251 / 49.6 | element 4 |
| 7 | 15.115 | 4.435 | air |  |
| 8 | 20.342 | 2.243 | 1.84666 / 23.8 | element 5 |
| 9 | 56.198 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.708 | 5.8 | 1.49842 / 76.7 | element 6, asphere |
| 12 | -34.307 | 0.304 | air | asphere |
| 13 | 11.901 | 2.747 | 1.497 / 81.6 | element 7 |
| 14 | -14.016 | 1 | 1.834 / 37.3 | element 8 |
| 15 | 9.4 | 0.435 | air |  |
| 16 | 17.216 | 2.266 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -24.807 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.937E-05 | -1.141E-07 | -4.468E-09 |
| 11 | 0 | -8.088E-05 | -1.122E-06 | 0 |
| 12 | 0 | 3.633E-04 | -7.727E-06 | 2.257E-07 |
| 16 | 0 | 6.59E-04 | -1.992E-05 | 0 |
| 17 | 0 | 7.315E-04 | 2.868E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.1 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.4 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 14.83 | mm | 0.0593 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00742 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.5 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
