# Zoom lens, 12 elements, 2.81 to 25.54 mm

- lens: US7646548B2/example-1
- source: US7646548B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.81 to 25.54
- f_number: not given
- half_field_deg: 30.03 to 3.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has 12
elements and 3 aspheric surfaces. The focal length is 2.81 to 25.54 mm, with a half field of 30.03
to 3.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.81 | not given | 30.03 | 0.5 | 14.712 | 7.418 | 1 | 0.802365 |
| 2 | 7.31 | not given | 11.415 | 7.645 | 7.567 | 3.944 | 4.474 | 0.802331 |
| 3 | 25.54 | not given | 3.295 | 13.556 | 1.656 | 3.666 | 4.752 | 0.801909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.322 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 18.6766 | 3.08 | 1.62041 / 60.3 | element 2 |
| 3 | -113.4087 | 0.2 | air |  |
| 4 | 17.1592 | 2.11 | 1.7725 / 49.6 | element 3 |
| 5 | 60.8291 | d5 | air |  |
| 6 | 60.8291 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 5.5185 | 2.04 | air |  |
| 8 | -7.34 | 0.4 | 1.835 / 43 | element 5 |
| 9 | 5.9722 | 1.88 | 1.92286 / 20.9 | element 6 |
| 10 | -33.2658 | d10 | air |  |
| 11 | -26.7336 | 0.6 | 1.7725 / 49.6 | element 7, asphere |
| 12 | -33.7334 | 1 | air |  |
| 13 | infinity | 3.12 | air | stop |
| 14 | 24.6742 | 2.2 | 1.5168 / 64.2 | element 8 |
| 15 | -7.0293 | 0.4 | 1.883 / 40.8 | element 9 |
| 16 | -11.434 | d16 | air |  |
| 17 | 26.1724 | 2.5 | 1.48749 / 70.4 | element 10, asphere |
| 18 | -7.8043 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | -11.0764 | d19 | air |  |
| 20 | -50 | 1.24 | 1.58913 / 61.3 | element 12, asphere |
| 21 | -13.4192 | 0.4 | air |  |
| 22 | infinity | 13.88 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -6.266E-05 | -1.1551E-05 | 1.0273E-06 | -2.4031E-08 |
| 17 | 0 | -7.8487E-05 | 2.092E-06 | -9.5471E-08 | 2.0499E-09 |
| 20 | 0 | -2.1209E-04 | -3.4048E-07 | 4.3077E-08 | -1.2019E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.81 | mm | 0.0112 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.802 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.31 | mm | 0.0292 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.802 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 25.54 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.802 | mm | 0.0128 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
