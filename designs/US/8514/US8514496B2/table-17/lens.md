# Zoom lens, 14 elements, 18.6 to 131.05 mm, f/3.6 to 5.75

- lens: US8514496B2/table-17
- source: US8514496B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 131.05
- f_number: 3.6 to 5.75
- half_field_deg: 38.31 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "High zoom-ratio zoom lens
system". It has 14 elements and 2 aspheric surfaces. The focal length is 18.6 to 131.05 mm at f/3.6
to 5.75, with a half field of 38.31 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 38.31 | 1.73 | 19.195 | 7.251 | 41.059084 |
| 2 | 70.06 | 5.17 | 11.17 | 33.08 | 5.917 | 2.714 | 66.499665 |
| 3 | 131.05 | 5.75 | 6.07 | 44.978 | 1.29 | 2 | 75.555694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.862 | 1.8 | 1.80518 / 25.5 | element 1 |
| 2 | 59.624 | 9.047 | 1.48749 / 70.4 | element 2 |
| 3 | -247.174 | 0.15 | air |  |
| 4 | 45.827 | 4.937 | 1.62644 / 60.1 | element 3 |
| 5 | 106.7 | d5 | air |  |
| 6 | 139.249 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 90.086 | 1.25 | 1.81115 / 45.6 | element 5 |
| 8 | 11.669 | 5.892 | air |  |
| 9 | -28.92 | 1.22 | 1.78251 / 48.6 | element 6 |
| 10 | 30.875 | 0.1 | air |  |
| 11 | 24.032 | 4.191 | 1.80518 / 25.5 | element 7 |
| 12 | -24.323 | 0.692 | air |  |
| 13 | -18.23 | 1.25 | 1.83481 / 42.7 | element 8 |
| 14 | -49.487 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 50.205 | 2.054 | 1.48749 / 70.4 | element 9 |
| 17 | -165.189 | 0.5 | air |  |
| 18 | 33.003 | 4.124 | 1.497 / 81.6 | element 10 |
| 19 | -21.047 | 1.3 | 1.70092 / 41.3 | element 11 |
| 20 | -3917.242 | d20 | air |  |
| 21 | 29.003 | 3.843 | 1.56935 / 46.7 | element 12 |
| 22 | -93.324 | 4.531 | air |  |
| 23 | 196.599 | 1.3 | 1.83481 / 37.1 | element 13 |
| 24 | 14.907 | 4.5 | 1.58636 / 60.9 | element 14 |
| 25 | -54.56 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.547E-05 | -1.143E-07 | 4.88E-10 | -1.036E-12 |
| 25 | 0 | 1.857E-05 | 3.422E-08 | 3.102E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.061 | mm | 0.164 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.31 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 70.06 | mm | 0.28 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.507 | mm | 0.266 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.17 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 131.05 | mm | 0.524 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.566 | mm | 0.302 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.07 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
