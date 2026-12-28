# Zoom lens, 12 elements, 14.18 to 41.19 mm, f/3.57 to 6.37

- lens: US8320052B2/example-3
- source: US8320052B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.18 to 41.19
- f_number: 3.57 to 6.37
- half_field_deg: 41.29 to 15.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 14.18 to
41.19 mm at f/3.57 to 6.37, with a half field of 41.29 to 15.23 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.18 | 3.57 | 41.29 | 29.33 | 2.32 | 5 |
| 2 | 24.19 | 4.7 | 25.73 | 14.72 | 2.27 | 19.73 |
| 3 | 41.19 | 6.37 | 15.235 | 1.14 | 14.89 | 20.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 343.458 | 2.7 | 1.7725 / 49.6 | element 1 |
| 2 | 22.253 | 2.65 | air |  |
| 3 | 56.701 | 2.32 | 1.58313 / 59.38 | element 2 |
| 4 | 12.937 | 7.41 | air | asphere |
| 5 | 26.735 | 2.99 | 1.84666 / 23.78 | element 3 |
| 6 | 55.317 | d6 | air |  |
| 7 | 55.298 | 1.8 | 1.883 / 40.76 | element 4 |
| 8 | -76.372 | 3.72 | air |  |
| 9 | infinity | 1.89 | air | stop |
| 10 | 13.655 | 4.41 | 1.497 / 81.54 | element 5, asphere |
| 11 | -25.749 | 1.07 | 1.91082 / 35.25 | element 6 |
| 12 | 24.162 | 0.54 | air |  |
| 13 | 32.987 | 1.26 | 1.5927 / 35.31 | element 7 |
| 14 | 16.457 | 0.4 | air |  |
| 15 | 9.944 | 2.99 | 1.51742 / 52.43 | element 8 |
| 16 | 18.029 | 3.02 | air |  |
| 17 | 23.4 | 5.32 | 1.497 / 81.61 | element 9, asphere |
| 18 | -70.906 | d18 | air | asphere |
| 19 | 715.284 | 1 | 1.834 / 37.16 | element 10 |
| 20 | 24.005 | 0.8 | 1.634 / 22.88 | element 11 |
| 21 | 56.715 | d21 | air | asphere |
| 22 | -60.709 | 4.6 | 1.7859 / 44.2 | element 12 |
| 23 | -31.188 | 10 | air |  |
| 24 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.617 | -4.41375E-06 | -1.89647E-07 | 3.00676E-09 | -2.64461E-11 | 8.44972E-14 |
| 10 | -0.225 | 4.7243E-05 | 4.16369E-07 | -9.11347E-10 | 1.54017E-10 | 0 |
| 17 | -2.601 | -1.86279E-04 | -1.12042E-06 | -8.77066E-08 | 6.52665E-10 | 0 |
| 18 | 9.155 | -7.64848E-06 | -1.76583E-07 | -4.93629E-08 | 7.06373E-10 | 0 |
| 21 | 0 | 1.11691E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.18 | mm | 0.0567 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.19 | mm | 0.0968 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.19 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
