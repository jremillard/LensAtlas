# Zoom lens, 8 elements, 5.15 to 38.72 mm, f/3.34 to 6.6

- lens: US8643959B2/table-5
- source: US8643959B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 38.72
- f_number: 3.34 to 6.6
- half_field_deg: 32.91 to 5.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 4 aspheric surfaces. The focal length is 5.15 to 38.72 mm at
f/3.34 to 6.6, with a half field of 32.91 to 5.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.34 | 32.91 | 0.34 | 17 | 0.15 | 6.82 | 1.05876 |
| 2 | 10.49 | 4.21 | 19.52 | 6.36 | 9.65 | 5.44 | 7.21 | 1.06021 |
| 3 | 38.72 | 6.6 | 5.72 | 15.73 | 1.52 | 21.85 | 5.72 | 1.07358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 22.744 | 0.6 | 1.92286 / 18.9 | element 1 |
| 3 | 17.837 | 2.94 | 1.77250 / 49.6 | element 2 |
| 4 | 174.904 | d4 | air |  |
| 5 | 222.422 | 0.5 | 1.85135 / 40.1 | element 3 |
| 6 | 5.302 | 2.8 | air | asphere |
| 7 | 96.286 | 0.4 | 1.48749 / 70.2 | element 4 |
| 8 | 21.625 | 0.1 | air |  |
| 9 | 9.622 | 1.19 | 1.95906 / 17.5 | element 5 |
| 10 | 18.121 | d10 | air |  |
| 11 | infinity | -0.4 | air |  |
| 12 | 5.358 | 1.53 | 1.76802 / 49.2 | element 6, asphere |
| 13 | -1173.342 | 0.2 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 6.827 | 0.45 | 1.92286 / 18.9 | element 7 |
| 16 | 3.876 | 1 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 7.777 | 1.99 | 1.58313 / 59.4 | element 8, asphere |
| 21 | 21.526 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.358713 | 9.41505E-05 | 5.22965E-06 | 5.9267E-08 |
| 12 | -0.937765 | 1.23083E-04 | -2.51504E-05 | -1.80171E-06 |
| 13 | 0 | -1.80904E-04 | -4.44899E-05 | 0 |
| 20 | -2.31052 | 4.76104E-04 | -2.96333E-06 | 5.57163E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.49 | mm | 0.042 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.72 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.72 deg, position 3 | 3.88 | mm | 0.0781 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
