# Zoom lens, 12 elements, 2.81 to 25.84 mm

- lens: US7646548B2/example-2
- source: US7646548B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.81 to 25.84
- f_number: not given
- half_field_deg: 30.02 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has 12
elements and 3 aspheric surfaces. The focal length is 2.81 to 25.84 mm, with a half field of 30.02
to 3.25 degrees. The table gives 3 positions.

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
| 1 | 2.81 | not given | 30.02 | 0.5 | 14.3 | 7.68 | 1 | 0.80234 |
| 2 | 7.31 | not given | 11.405 | 7.465 | 7.335 | 4.087 | 4.593 | 0.802153 |
| 3 | 25.84 | not given | 3.255 | 13.2 | 1.6 | 3.61 | 5.07 | 0.802237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.3973 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 18.1212 | 3.06 | 1.603 / 65.5 | element 2 |
| 3 | -152.9985 | 0.2 | air |  |
| 4 | 17.183 | 2.09 | 1.755 / 52.3 | element 3 |
| 5 | 61.421 | d5 | air |  |
| 6 | 60.5802 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 5.4893 | 2 | air |  |
| 8 | -7.2609 | 0.4 | 1.835 / 43 | element 5 |
| 9 | 5.8376 | 1.83 | 1.92286 / 20.9 | element 6 |
| 10 | -41.6015 | d10 | air |  |
| 11 | -46.0129 | 0.6 | 1.7725 / 49.6 | element 7, asphere |
| 12 | -54.1124 | 1 | air |  |
| 13 | infinity | 3.6 | air | stop |
| 14 | 22.4317 | 2.26 | 1.5168 / 64.2 | element 8 |
| 15 | -7.1997 | 0.4 | 1.883 / 40.8 | element 9 |
| 16 | -12.0271 | d16 | air |  |
| 17 | 38.3138 | 2.24 | 1.603 / 65.5 | element 10, asphere |
| 18 | -8.9575 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | -14.0066 | d19 | air |  |
| 20 | -50 | 1.24 | 1.58913 / 61.3 | element 12, asphere |
| 21 | -13.6205 | 0.4 | air |  |
| 22 | infinity | 13.88 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -5.2747E-05 | -1.2407E-05 | 1.2032E-06 | -3.1716E-08 |
| 17 | 0 | -6.9601E-05 | 1.6009E-06 | -6.7896E-08 | 1.2194E-09 |
| 20 | 0 | -1.9629E-04 | -1.1175E-06 | 6.9309E-08 | -1.4446E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.81 | mm | 0.0112 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.802 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.31 | mm | 0.0292 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.802 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 25.84 | mm | 0.103 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.802 | mm | 0.0129 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
