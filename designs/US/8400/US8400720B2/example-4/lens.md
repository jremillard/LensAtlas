# Projection zoom lens, 15 elements, 34.01 to 57.95 mm, f/1.99 to 2.81

- lens: US8400720B2/example-4
- source: US8400720B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.01 to 57.95
- f_number: 1.99 to 2.81
- half_field_deg: 21 to 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and image projection apparatus including
the same". It has 15 elements with 2 aspheric surfaces. The focal length is 34.01 to 57.95 mm at
f/1.99 to 2.81, with a half field of 21 to 12.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d14 | d17 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 34.01 | 1.99 | 21 | 34.44 | 20.34 | 5.72 | 1.5 | 1 | 7.227256 |
| 2 | 46.28 | 2.41 | 15.8 | 13.83 | 14.56 | 8.35 | 6.59 | 19.67 | 6.93711 |
| 3 | 57.95 | 2.81 | 12.8 | 3.61 | 2.5 | 7.55 | 18.37 | 30.97 | 6.591262 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.76 | 7 | 1.8052 / 25.42 |  |
| 2 | 21.5 | 8.89 | air |  |
| 3 | 111.35 | 2.5 | 1.5831 / 59.38 | asphere |
| 4 | 35.27 | 8.75 | air | asphere |
| 5 | -35.12 | 1.8 | 1.4875 / 70.24 |  |
| 6 | 936.16 | 3.31 | 1.8052 / 25.42 |  |
| 7 | -89.45 | 3.02 | air |  |
| 8 | -225.94 | 2.95 | 1.7292 / 54.68 |  |
| 9 | -74.01 | d9 | air |  |
| 10 | 50.3 | 5.19 | 1.4875 / 70.24 |  |
| 11 | -1793.52 | d11 | air |  |
| 12 | 52.82 | 3.13 | 1.8467 / 23.78 |  |
| 13 | 166.6 | 5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 8307.24 | 1.5 | 1.6989 / 30.13 |  |
| 16 | 26.14 | 5.45 | 1.5163 / 64.14 |  |
| 17 | -175.54 | d17 | air |  |
| 18 | 36.23 | 4.91 | 1.5163 / 64.14 |  |
| 19 | -66.13 | 2.3 | 1.6727 / 32.10 |  |
| 20 | 29.41 | 6.99 | air |  |
| 21 | -20.5 | 1.35 | 1.7205 / 34.71 |  |
| 22 | 88.73 | 8.33 | 1.4875 / 70.24 |  |
| 23 | -26.51 | 0.5 | air |  |
| 24 | 136.75 | 8.06 | 1.497 / 81.54 |  |
| 25 | -38.52 | d25 | air |  |
| 26 | 82.52 | 4.57 | 1.8081 / 22.76 |  |
| 27 | -328.51 | 1.5 | air |  |
| 28 | infinity | 31.74 | 1.5163 / 64.14 | plane plate |
| 29 | infinity | 7.5 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | 19.5 | 1.8052 / 25.43 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.983E-06 | 6.051E-09 | -3.078E-12 | -4.763E-14 | 2.063E-17 |
| 4 | 0 | -1.086E-05 | -9.85E-10 | 5.575E-13 | -1.046E-13 | 7.12E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.01 | mm | 0.136 | printed | Table 4 |
| f_2 | focal length | position 2 | 46.28 | mm | 0.185 | printed | Table 4 |
| f_3 | focal length | position 3 | 57.95 | mm | 0.232 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image distance is used behind the last prism; the patent prints only the back focus
  in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
