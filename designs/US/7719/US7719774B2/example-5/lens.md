# Zoom lens, 9 elements, 6.62 to 45.48 mm, f/3.04 to 4.96

- lens: US7719774B2/example-5
- source: US7719774B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.48
- f_number: 3.04 to 4.96
- half_field_deg: 33.4 to 4.815
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to
45.48 mm at f/3.04 to 4.96, with a half field of 33.4 to 4.815 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.04 | 33.4 | 0.52 | 11.72 | 4.3 | 4.71 |
| 2 | 17.07 | 4.2 | 12.67 | 5.81 | 6.73 | 11.42 | 4.08 |
| 3 | 45.48 | 4.96 | 4.815 | 10.65 | 0.91 | 15.43 | 3.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.646 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 13.881 | 3.7 | 1.7432 / 49.34 | element 2 |
| 3 | -90.27 | d3 | air | asphere |
| 4 | -33.942 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 12.719 | 1.98 | air | asphere |
| 6 | -12.262 | 0.61 | 1.883 / 40.76 | element 4 |
| 7 | 12.142 | 2.05 | 1.94595 / 17.98 | element 5 |
| 8 | -150 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.763 | 2 | 1.58313 / 59.46 | element 6, asphere |
| 11 | -15.446 | 0.15 | air | asphere |
| 12 | 8.65 | 2.1 | 1.6968 / 55.53 | element 7 |
| 13 | -32.978 | 0.4 | 1.68893 / 31.07 | element 8 |
| 14 | 3.627 | d14 | air |  |
| 15 | 45.965 | 2.25 | 1.58313 / 59.46 | element 9, asphere |
| 16 | -12.05 | d16 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.72873E-05 | 1.00905E-08 | -1.35814E-09 | 1.33056E-11 |
| 4 | 0 | 2.52626E-04 | -1.14136E-06 | 1.04373E-07 | -2.35489E-09 |
| 5 | 0 | 1.22053E-04 | 7.13556E-06 | 1.70641E-07 | 0 |
| 10 | -2.533 | 6.31518E-04 | -5.74248E-07 | -6.32104E-06 | 0 |
| 11 | 0 | 0 | 0 | -6.29881E-06 | 5.97918E-08 |
| 15 | 0 | -3.54293E-05 | 5.1993E-06 | -1.74258E-07 | 1.54906E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.276 | mm | 0.0251 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.619 | mm | 0.0225 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 45.48 | mm | 0.182 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.729 | mm | 0.0227 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.24016),
  `bf_3` (calculated 4.67586). The printed values are about 0.04 mm longer than the sum of the
  printed spaces behind the last lens; the calculated paraxial focus agrees with that sum.
