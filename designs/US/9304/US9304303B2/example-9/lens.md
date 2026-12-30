# Zoom lens, 14 elements, 4.15 to 141.65 mm, f/3.24 to 5.9

- lens: US9304303B2/example-9
- source: US9304303B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.15 to 141.65
- f_number: 3.24 to 5.9
- half_field_deg: 43.95 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 14 elements and 5 aspheric surfaces. The focal length is 4.15 to 141.65
mm at f/3.24 to 5.9, with a half field of 43.95 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.15 | 3.24 | 43.95 | 0.957 | 38.89 | 6.83 | 5.095 | 2.507162 |
| 2 | 24.23 | 5.08 | 9.4 | 24.468 | 11.816 | 8.362 | 20.828 | 2.565439 |
| 3 | 141.65 | 5.9 | 1.6 | 44.454 | 1.857 | 16.157 | 25.304 | 2.59359 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.943 | 1.4 | 1.91082 / 35.25 | element 1 |
| 2 | 35.473 | 5.025 | 1.497 / 81.61 | element 2 |
| 3 | -862.664 | 0.1 | air |  |
| 4 | 34.115 | 4.286 | 1.618 / 63.39 | element 3 |
| 5 | 155.225 | d5 | air |  |
| 6 | -499.848 | 0.7 | 1.90366 / 31.32 | element 4 |
| 7 | 9.011 | 5.209 | air |  |
| 8 | -15.202 | 0.118 | 1.5179 / 52.31 | element 5, asphere |
| 9 | -15.437 | 0.6 | 1.85135 / 40.1 | element 6 |
| 10 | 15.988 | 2.365 | 1.94595 / 17.98 | element 7 |
| 11 | -40.505 | d11 | air |  |
| 12 | infinity | 1.15 | air | stop |
| 13 | 9.533 | 2.815 | 1.72903 / 54.04 | element 8, asphere |
| 14 | -22.443 | 3.91 | 1.83481 / 42.72 | element 9 |
| 15 | 13.103 | 0.903 | air |  |
| 16 | 15.256 | 2.5 | 1.90366 / 31.32 | element 10 |
| 17 | 7.375 | 1.828 | 1.62263 / 58.16 | element 11 |
| 18 | -67.295 | d18 | air | asphere |
| 19 | 12.51 | 2.474 | 1.57098 / 50.8 | element 12 |
| 20 | -64.719 | 0.7 | 1.90366 / 31.32 | element 13 |
| 21 | 39.234 | d21 | air |  |
| 22 | -52.951 | 1.8 | 1.53048 / 55.72 | element 14, asphere |
| 23 | -26.122 | 0.6 | air | asphere |
| 24 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 8.4203098E-05 | -3.7506313E-07 | 3.1714128E-08 | -3.6749906E-10 |
| 13 | 0.0192 | -4.8766973E-05 | -1.3321288E-07 | 3.0172647E-09 | -1.9794136E-10 |
| 18 | 0 | 1.7150084E-04 | 1.9458234E-06 | 8.5501879E-08 | 0 |
| 22 | 0 | -1.5044471E-03 | 5.5604525E-05 | -2.3243027E-06 | -6.592971E-10 |
| 23 | 0 | -2.1486983E-03 | 1.2910881E-04 | -5.7900978E-06 | 7.7972516E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15 | mm | 0.0166 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 24.23 | mm | 0.0969 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.56 | mm | 0.0121 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 141.65 | mm | 0.567 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.59 | mm | 0.0708 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
