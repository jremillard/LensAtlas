# Zoom lens, 8 elements, 5.15 to 48.68 mm, f/2.74 to 6.08

- lens: US8643959B2/table-4
- source: US8643959B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 48.68
- f_number: 2.74 to 6.08
- half_field_deg: 32.91 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 4 aspheric surfaces. The focal length is 5.15 to 48.68 mm at
f/2.74 to 6.08, with a half field of 32.91 to 4.55 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 2.74 | 32.91 | 0.5 | 23.23 | 8.54 | 0.5 | 0.89589 |
| 2 | 10.46 | 2.69 | 19.58 | 8.52 | 8.32 | 4.2 | 6.06 | 0.90235 |
| 3 | 48.68 | 6.08 | 4.55 | 17.98 | 0.74 | 26.08 | 0.31 | 0.89215 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 26.465 | 0.6 | 1.92286 / 18.9 | element 1 |
| 3 | 20.266 | 2.98 | 1.77250 / 49.6 | element 2 |
| 4 | 132.234 | d4 | air |  |
| 5 | -4024.505 | 0.5 | 1.85135 / 40.1 | element 3 |
| 6 | 7.215 | 2.8 | air | asphere |
| 7 | 198.088 | 0.4 | 1.48749 / 70.2 | element 4 |
| 8 | 14.871 | 0.1 | air |  |
| 9 | 9.715 | 1.31 | 1.95906 / 17.5 | element 5 |
| 10 | 16.121 | d10 | air |  |
| 11 | infinity | -0.4 | air |  |
| 12 | 4.823 | 1.7 | 1.76802 / 49.2 | element 6, asphere |
| 13 | 3986.156 | 0.2 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 5.787 | 0.45 | 1.92286 / 18.9 | element 7 |
| 16 | 3.425 | 1 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 14.022 | 1.64 | 1.58313 / 59.4 | element 8, asphere |
| 21 | -63.562 | d21 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.178247 | 6.06183E-05 | 1.34856E-07 | 5.6611E-08 |
| 12 | -0.84548 | 2.71785E-04 | 2.97341E-06 | -2.32851E-07 |
| 13 | 0 | 1.82999E-04 | -5.92472E-06 | 0 |
| 20 | -26.5149 | 1.00348E-03 | -2.95398E-05 | 5.05159E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.46 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.68 | mm | 0.195 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
