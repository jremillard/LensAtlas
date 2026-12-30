# Zoom lens, 13 elements, 6.69 to 63.03 mm, f/3.1 to 5.54

- lens: US7889436B2/example-5
- source: US7889436B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 63.03
- f_number: 3.1 to 5.54
- half_field_deg: 30.08 to 3.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
13 elements and 4 aspheric surfaces. The focal length is 6.69 to 63.03 mm at f/3.1 to 5.54, with a
half field of 30.08 to 3.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 3.1 | 30.08 | 0.75 | 9.86 | 14.05 | 2.66 | 9.44 | 5.104898 |
| 2 | 17.74 | 3.87 | 12.32 | 7.33 | 4.36 | 4.87 | 2.78 | 13.27 | 10.32662 |
| 3 | 63.03 | 5.54 | 3.52 | 15.29 | 0.81 | 0.5 | 2.95 | 23.82 | 4.020084 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.287 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 22.5 | 3.72 | 1.59201 / 67 | element 2 |
| 3 | 337.014 | 0.08 | air |  |
| 4 | 22.221 | 3.02 | 1.7725 / 49.6 | element 3 |
| 5 | 85.423 | d5 | air |  |
| 6 | 241.556 | 1 | 1.84862 / 40 | element 4 |
| 7 | 7.319 | 3.24 | air | asphere |
| 8 | -16.585 | 0.75 | 1.7725 / 49.6 | element 5 |
| 9 | 28.603 | 0.05 | air |  |
| 10 | 17.01 | 1.58 | 1.94595 / 18 | element 6 |
| 11 | -268.954 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | 162.477 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | 55.082 | d15 | air |  |
| 16 | 7.893 | 3.12 | 1.58913 / 61.1 | element 8, asphere |
| 17 | -31.205 | 0.19 | air |  |
| 18 | -206.191 | 0.55 | 1.8061 / 33.3 | element 9 |
| 19 | 13.007 | 1.72 | air |  |
| 20 | infinity | 4.17 | air | stop |
| 21 | 11.285 | 2.85 | 1.497 / 81.6 | element 10, asphere |
| 22 | -42.485 | d22 | air |  |
| 23 | -7.778 | 0.55 | 1.7432 / 49.3 | element 11 |
| 24 | -12.738 | d24 | air |  |
| 25 | 22.07 | 2.49 | 1.6935 / 53.2 | element 12, asphere |
| 26 | -43.37 | 0.55 | 1.84666 / 23.9 | element 13 |
| 27 | -10000 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0253272 | 7.2594E-06 | -3.82125E-07 | 2.31405E-08 | 2.3323E-10 |
| 16 | -0.416021 | -5.25909E-05 | -7.99241E-07 | -3.79321E-10 | 0 |
| 21 | -0.407748 | -5.40459E-05 | 1.43022E-06 | -4.39568E-08 | 1.62988E-09 |
| 25 | 0.693554 | 3.70565E-06 | -8.05622E-07 | 3.60423E-08 | -4.98167E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.74 | mm | 0.071 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.34 | mm | 0.0414 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 63.03 | mm | 0.252 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.02 | mm | 0.0315 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
