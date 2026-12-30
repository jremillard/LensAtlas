# Zoom lens, 8 elements, 5.16 to 39 mm, f/3.28 to 6.08

- lens: US8643959B2/table-2
- source: US8643959B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 39
- f_number: 3.28 to 6.08
- half_field_deg: 32.87 to 5.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 2 aspheric surfaces. The focal length is 5.16 to 39 mm at
f/3.28 to 6.08, with a half field of 32.87 to 5.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.28 | 32.87 | 0.4 | 16.84 | 4.47 | 4.67 | 1.45607 |
| 2 | 12.03 | 4.25 | 17.85 | 4.38 | 5.98 | 2.81 | 10.56 | 1.46007 |
| 3 | 39 | 6.08 | 5.67 | 14.59 | 0.83 | 14.9 | 10.17 | 1.46455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 20.269 | 0.45 | 1.92286 / 18.9 | element 1 |
| 3 | 15.575 | 2 | 1.77250 / 49.6 | element 2 |
| 4 | 109.116 | d4 | air |  |
| 5 | 221.120 | 0.4 | 1.88300 / 40.8 | element 3 |
| 6 | 6.105 | 2.75 | air |  |
| 7 | -12.882 | 0.4 | 1.88300 / 40.8 | element 4 |
| 8 | -108.916 | 0.1 | air |  |
| 9 | 17.878 | 1.2 | 1.95906 / 17.5 | element 5 |
| 10 | -138.781 | d10 | air |  |
| 11 | infinity | -0.4 | air | stop |
| 12 | 4.542 | 1.75 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -38.384 | 0.2 | air | asphere |
| 14 | 4.916 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 3.317 | 1.4 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 17.996 | 1.05 | 1.51633 / 64.1 | element 8 |
| 18 | -266.369 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.40887 | 9.8713E-04 | -1.25523E-06 | 1.88112E-08 |
| 13 | -129.108 | 2.22366E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.03 | mm | 0.0481 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.67 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
