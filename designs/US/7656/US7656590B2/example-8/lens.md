# Zoom lens, 6 elements, 8.16 to 23.5 mm, f/2.89 to 5.49

- lens: US7656590B2/example-8
- source: US7656590B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.16 to 23.5
- f_number: 2.89 to 5.49
- half_field_deg: 31.37 to 10.845
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 8.16 to 23.5 mm at f/2.89 to 5.49, with a
half field of 31.37 to 10.845 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.89 | 31.37 | 14.75 | 1.1 | 2.5 | 4.97 |
| 2 | 10.44 | 3.3 | 24.22 | 10.89 | 3.82 | 2.33 | 4.4 |
| 3 | 13.55 | 3.84 | 18.595 | 7.57 | 5.84 | 3.25 | 4 |
| 4 | 18.12 | 4.63 | 13.97 | 4.75 | 7.63 | 5.45 | 3.57 |
| 5 | 23.5 | 5.49 | 10.845 | 2.53 | 9.42 | 7.72 | 3.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.89 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 15.93 | 0.68 | 1.63494 / 23.22 | element 2 |
| 3 | 49.617 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 4.953 | 1.68 | 1.6935 / 53.21 | element 3, asphere |
| 6 | -30.326 | 0.2 | air | asphere |
| 7 | 9.435 | 1.52 | 1.8081 / 22.76 | element 4 |
| 8 | 3.555 | d8 | air |  |
| 9 | 80 | 0.8 | 1.52542 / 55.78 | element 5 |
| 10 | 26.236 | d10 | air | asphere |
| 11 | -82.545 | 1.9 | 1.7432 / 49.34 | element 6 |
| 12 | -10.496 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -16.025 | -3.1131E-04 | 1.28912E-05 | -2.32621E-07 | 1.94746E-09 |
| 3 | 70.098 | 2.81845E-05 | 1.91821E-07 | 5.60745E-08 | -2.4883E-09 |
| 5 | -1.211 | 4.77122E-04 | 2.36137E-06 | 3.39207E-07 | 2.60202E-09 |
| 6 | 0 | 4.20224E-04 | -3.82318E-06 | 0 | 0 |
| 10 | 0 | 3.32937E-05 | 4.4649E-06 | -2.08795E-06 | 7.95117E-08 |
| 12 | -9.714 | -7.62805E-04 | 1.43896E-05 | -6.63909E-08 | -7.05542E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 10.44 | mm | 0.0418 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 13.55 | mm | 0.0542 | printed | lens table of Example 8 in text.md |
| f_4 | focal length | position 4 | 18.12 | mm | 0.0725 | printed | lens table of Example 8 in text.md |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.37 deg, position 1 | 4.55 | mm | 0.091 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
