# Zoom lens, 11 elements, 2.95 to 22.72 mm, f/1.44 to 3.99

- lens: US9784955B2/table-1
- source: US9784955B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.95 to 22.72
- f_number: 1.44 to 3.99
- half_field_deg: 59 to 7.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 2.95 to 22.72
mm at f/1.44 to 3.99, with a half field of 59 to 7.97 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d10 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.95 | 1.44 | 59 | 0.8 | 41.2 | 1.45 | 3.2 | 2.79702 |
| 2 | 12.41 | 2.52 | 14.4 | 25.56 | 7.01 | 10.29 | 3.8 | 2.78643 |
| 3 | 22.72 | 3.99 | 7.97 | 20.82 | 1.1 | 23.29 | 1.44 | 2.77525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.749 | 3.9 | 1.63854 / 55.4 | element 1 |
| 2 | 33.767 | d2 | air |  |
| 3 | 24.714 | 0.9 | 2.00100 / 29.1 | element 2 |
| 4 | 11.533 | 5.54 | air |  |
| 5 | 32.064 | 0.7 | 1.88300 / 40.8 | element 3 |
| 6 | 11.142 | 5.95 | air |  |
| 7 | -20.869 | 0.7 | 1.49700 / 81.5 | element 4 |
| 8 | 53.368 | 0.15 | air |  |
| 9 | 27.321 | 2.25 | 1.95906 / 17.5 | element 5 |
| 10 | 578.026 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 9.995 | 3.89 | 1.49710 / 81.6 | element 6, asphere |
| 13 | -27.095 | 0.15 | air | asphere |
| 14 | 9.127 | 0.5 | 1.69895 / 30.1 | element 7 |
| 15 | 6.391 | 0.38 | air |  |
| 16 | 6.58 | 2.02 | 1.91082 / 35.3 | element 8 |
| 17 | 8.358 | 1.16 | air |  |
| 18 | 17.803 | 0.45 | 2.00100 / 29.1 | element 9 |
| 19 | 5.574 | 2.79 | 1.49700 / 81.5 | element 10 |
| 20 | -24.123 | d20 | air |  |
| 21 | -9.858 | 2.7 | 1.85135 / 40.1 | element 11, asphere |
| 22 | -8.589 | d22 | air | asphere |
| 23 | infinity | 1.2 | 1.51633 / 64.1 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -6.6747E-05 | -1.10112E-06 | 2.62703E-08 | -4.90138E-10 |
| 13 | 0 | 1.21543E-04 | -8.85126E-07 | 2.2766E-08 | -3.99041E-10 |
| 21 | 0 | -1.66928E-04 | 7.24031E-06 | -2.20615E-07 | 1.04619E-08 |
| 22 | 0 | 9.89242E-05 | 3.96707E-06 | -8.34099E-08 | 3.58727E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.95 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.41 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.4 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 22.72 | mm | 0.0909 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.97 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
