# Zoom lens, 9 elements, 6.61 to 44.53 mm, f/3.29 to 5.14

- lens: US7719774B2/example-7
- source: US7719774B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 44.53
- f_number: 3.29 to 5.14
- half_field_deg: 33.59 to 4.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.61 to
44.53 mm at f/3.29 to 5.14, with a half field of 33.59 to 4.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.29 | 33.59 | 0.67 | 13.82 | 2.87 | 5.24 |
| 2 | 17.27 | 4.84 | 12.65 | 6.69 | 8.27 | 11.81 | 3.77 |
| 3 | 44.53 | 5.14 | 4.89 | 13.63 | 1.67 | 13.39 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.029 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.721 | 3.1 | 1.6935 / 53.21 | element 2 |
| 3 | -64.356 | d3 | air | asphere |
| 4 | -19.034 | 0.92 | 1.883 / 40.76 | element 3, asphere |
| 5 | 8.072 | 1 | air | asphere |
| 6 | 10.147 | 2 | 1.92286 / 18.9 | element 4 |
| 7 | 70.885 | 0.48 | air |  |
| 8 | -35.556 | 0.62 | 1.8061 / 40.92 | element 5 |
| 9 | 26.083 | d9 | air |  |
| 10 | infinity | 0.14 | air | stop |
| 11 | 5.02 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 12 | -14.716 | 0.1 | air | asphere |
| 13 | 7.125 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | 26.539 | 0.69 | 1.6668 / 33.05 | element 8 |
| 15 | 3.488 | d15 | air |  |
| 16 | 23.816 | 1.94 | 1.6935 / 53.21 | element 9, asphere |
| 17 | -27.84 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3514E-05 | -2.33435E-08 | 1.23757E-10 | -8.10882E-13 |
| 4 | 0 | 1.30512E-04 | 1.47815E-06 | -6.81221E-10 | -2.70048E-10 |
| 5 | 0 | -1.58194E-04 | 5.63542E-06 | -1.07321E-07 | 4.05133E-09 |
| 11 | 0 | -8.53942E-04 | -6.82689E-06 | -8.49045E-07 | 2.14012E-07 |
| 12 | 0 | 5.35563E-04 | 7.59298E-06 | -6.23472E-07 | 3.16243E-07 |
| 16 | 0 | 3.05386E-04 | -6.20989E-06 | -1.59636E-06 | 5.53535E-08 |
| 17 | 0 | 2.79885E-04 | -2.10615E-05 | -1.0894E-06 | 4.7248E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.712 | mm | 0.0268 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 17.27 | mm | 0.0691 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.26 | mm | 0.032 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 44.53 | mm | 0.178 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.638 | mm | 0.0223 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.75633),
  `bf_2` (calculated 5.23526), `bf_3` (calculated 4.6793). The printed values are about 0.04 mm
  longer than the sum of the printed spaces behind the last lens; the calculated paraxial focus
  agrees with that sum.
