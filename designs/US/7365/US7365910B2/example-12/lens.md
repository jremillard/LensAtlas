# Zoom lens, 8 elements, 5.02898 to 14.52092 mm, f/2.6544 to 4.5079

- lens: US7365910B2/example-12
- source: US7365910B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.02898 to 14.52092
- f_number: 2.6544 to 4.5079
- half_field_deg: 32.4 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 8
elements and 3 aspheric surfaces. The focal length is 5.02898 to 14.52092 mm at f/2.6544 to 4.5079,
with a half field of 32.4 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.02898 | 2.6544 | 32.4 | 14.6186 | 3.75585 | 3.16733 |
| 2 | 8.69474 | 3.5217 | 19.1 | 7.39251 | 8.20107 | 5.96897 |
| 3 | 14.52092 | 4.5079 | 11.3 | 1.8 | 4.39975 | 15.38987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.2761 | 5.1 | 1.50913 / 56.2 | element 1, asphere |
| 2 | infinity | 5.7941 | 1.50913 / 56.2 |  |
| 3 | infinity | 2.1 | air |  |
| 4 | -6.4892 | 0.8 | 1.64 / 60.07 | element 2 |
| 5 | -84.1654 | 1.1935 | 1.84666 / 23.78 | element 3 |
| 6 | -16.8306 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 34.9225 | 1.4006 | 1.7433 / 49.33 | element 4, asphere |
| 9 | -15.2934 | 0.15 | air |  |
| 10 | 6.121 | 3.3481 | 1.618 / 63.33 | element 5 |
| 11 | 27.4556 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | 4.9467 | d12 | air |  |
| 13 | 13.638 | 1.4415 | 1.51633 / 64.14 | element 7 |
| 14 | -143.7586 | d14 | air |  |
| 15 | -19.5436 | 1.3641 | 1.58913 / 61.25 | element 8 |
| 16 | -7.1346 | 0.8 | air | asphere |
| 17 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.9669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.2165E-04 | -9.1756E-07 | 4.1788E-09 |
| 8 | 0 | -1.2083E-04 | 1.1516E-07 | -2.9381E-08 |
| 16 | 0 | 1.3137E-03 | -2.0878E-05 | 4.9397E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02898 | mm | 0.0201 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 8.69474 | mm | 0.0348 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 14.52092 | mm | 0.0581 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
