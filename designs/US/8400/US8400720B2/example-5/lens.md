# Projection zoom lens, 15 elements, 34 to 61.29 mm, f/1.99 to 2.846

- lens: US8400720B2/example-5
- source: US8400720B2
- example: Example 5, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34 to 61.29
- f_number: 1.99 to 2.846
- half_field_deg: 21.05 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and image projection apparatus including
the same". It has 15 elements with 2 aspheric surfaces. The focal length is 34 to 61.29 mm at f/1.99
to 2.846, with a half field of 21.05 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 34 | 1.99 | 21.05 | 43.33 | 21.29 | 4.52 | 5.08 | 1 | 7.204224 |
| 2 | 47.61 | 2.372 | 15.4 | 16.67 | 22.63 | 9.22 | 3.47 | 23.23 | 6.867518 |
| 3 | 61.29 | 2.846 | 12.1 | 3.81 | 9.94 | 4.81 | 19.37 | 37.3 | 6.42745 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.11 | 6.43 | 1.8052 / 25.42 |  |
| 2 | 22.43 | 8.14 | air |  |
| 3 | 82.38 | 2.5 | 1.5831 / 59.38 | asphere |
| 4 | 33.63 | 9.58 | air | asphere |
| 5 | -37.65 | 1.8 | 1.4875 / 70.24 |  |
| 6 | 333.65 | 4.12 | 1.8052 / 25.42 |  |
| 7 | -92.09 | 3.12 | air |  |
| 8 | -1001.22 | 2.84 | 1.7292 / 54.68 |  |
| 9 | -116.4 | d9 | air |  |
| 10 | 48.82 | 5 | 1.497 / 81.54 |  |
| 11 | 3363.81 | d11 | air |  |
| 12 | 49.92 | 3.38 | 1.8052 / 25.42 |  |
| 13 | 182.28 | d13 | air | stop |
| 14 | 130.77 | 1.5 | 1.6398 / 34.47 |  |
| 15 | 23.09 | 5.52 | 1.5163 / 64.14 |  |
| 16 | 134.51 | d16 | air |  |
| 17 | 35.94 | 5.01 | 1.5163 / 64.14 |  |
| 18 | -52.92 | 1 | 1.6727 / 32.10 |  |
| 19 | 28.27 | 6.78 | air |  |
| 20 | -21.18 | 1.35 | 1.7205 / 34.71 |  |
| 21 | 77.65 | 8.18 | 1.4875 / 70.24 |  |
| 22 | -27.15 | 0.5 | air |  |
| 23 | 109.01 | 7.26 | 1.497 / 81.54 |  |
| 24 | -40.36 | d24 | air |  |
| 25 | 87.05 | 4.25 | 1.8081 / 22.76 |  |
| 26 | -389.82 | 1.51 | air |  |
| 27 | infinity | 31.74 | 1.5163 / 64.14 | plane plate |
| 28 | infinity | 7.5 | 1.5163 / 64.14 | plane plate |
| 29 | infinity | 19.5 | 1.8052 / 25.43 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.036E-06 | 5.921E-09 | -1.642E-12 | -3.397E-14 | 2.639E-18 |
| 4 | 0 | -1.062E-05 | -1.151E-09 | 4.503E-12 | -8.911E-14 | 4.454E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.136 | printed | Table 5 |
| f_2 | focal length | position 2 | 47.61 | mm | 0.19 | printed | Table 5 |
| f_3 | focal length | position 3 | 61.29 | mm | 0.245 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image distance is used behind the last prism; the patent prints only the back focus
  in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
