# Zoom lens, 8 elements, 5.15 to 48.5 mm, f/2.51 to 6.08

- lens: US8643959B2/table-3
- source: US8643959B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 48.5
- f_number: 2.51 to 6.08
- half_field_deg: 32.91 to 4.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 4 aspheric surfaces. The focal length is 5.15 to 48.5 mm at
f/2.51 to 6.08, with a half field of 32.91 to 4.57 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 2.51 | 32.91 | 0.38 | 14.65 | 4.76 | 3.33 | 1.04951 |
| 2 | 10.51 | 2.94 | 19.5 | 5.19 | 7.13 | 5.38 | 5.78 | 1.04588 |
| 3 | 48.5 | 6.08 | 4.57 | 11.96 | 0.69 | 27.67 | 3.35 | 1.06887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 19.390 | 0.6 | 1.92286 / 18.9 | element 1 |
| 3 | 14.802 | 2.75 | 1.77250 / 49.6 | element 2 |
| 4 | 160.996 | d4 | air |  |
| 5 | 546.228 | 0.5 | 1.85135 / 40.1 | element 3 |
| 6 | 6.131 | 2.65 | air | asphere |
| 7 | -19.955 | 0.4 | 1.48749 / 70.2 | element 4 |
| 8 | 14.333 | 0.1 | air |  |
| 9 | 9.714 | 1.08 | 1.95906 / 17.5 | element 5 |
| 10 | 20.563 | d10 | air |  |
| 11 | infinity | -0.4 | air |  |
| 12 | 4.673 | 1.6 | 1.76802 / 49.2 | element 6, asphere |
| 13 | -59.081 | 0.2 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 6.356 | 0.45 | 1.92286 / 18.9 | element 7 |
| 16 | 3.482 | 1 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 11.655 | 1.72 | 1.58313 / 59.4 | element 8, asphere |
| 21 | -1538.632 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0.0275945 | 5.52482E-05 | -8.02334E-08 | 5.80968E-08 |
| 12 | -0.625371 | -9.23742E-05 | -3.73035E-06 | -7.07523E-07 |
| 13 | 0 | 3.3705E-04 | -1.58765E-05 | 0 |
| 20 | -0.670977 | 1.54497E-05 | 6.72109E-07 | 1.55464E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.51 | mm | 0.042 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.57 deg, position 3 | 3.88 | mm | 0.0789 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
