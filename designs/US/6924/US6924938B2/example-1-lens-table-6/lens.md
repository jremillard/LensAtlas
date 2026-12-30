# Zoom lens, 11 elements, 5.898 to 23.605 mm

- lens: US6924938B2/example-1-lens-table-6
- source: US6924938B2
- example: Example 1 lens table 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.898 to 23.605
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 11 elements and 3 aspheric surfaces. The focal length is 5.898 to 23.605 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.898 | not given | not given | 1.084 | 12.884 | 5.226 | 1.001795 |
| 2 | 11.177 | not given | not given | 5.946 | 4.759 | 8.702 | 1.00209 |
| 3 | 23.605 | not given | not given | 16.881 | 0.91 | 10.244 | 1.0038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.992 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.879 | 3.499 | 1.56384 / 60.8 | element 2 |
| 3 | 125.477 | 0.1 | air |  |
| 4 | 22.003 | 2.758 | 1.788 / 47.5 | element 3 |
| 5 | 49.308 | d5 | air |  |
| 6 | 52.156 | 0.8 | 1.78472 / 25.7 | element 4, asphere |
| 7 | 5.356 | 4.31 | air |  |
| 8 | -9.221 | 0.8 | 1.497 / 81.6 | element 5 |
| 9 | 11.763 | 1.532 | 1.84666 / 23.8 | element 6 |
| 10 | -44.183 | d10 | air |  |
| 11 | infinity | 0.245 | air | stop |
| 12 | 8.247 | 2.509 | 1.60342 / 38 | element 7, asphere |
| 13 | -25.143 | 2.064 | air |  |
| 14 | 15.998 | 0.8 | 1.834 / 37.3 | element 8 |
| 15 | 4.105 | 2.812 | 1.72 / 50.3 | element 9 |
| 16 | -5.274 | 0.816 | 1.80518 / 25.5 | element 10 |
| 17 | 7.832 | 1.209 | air |  |
| 18 | 9.914 | 3.565 | 1.59551 / 39.2 | element 11, asphere |
| 19 | -15.402 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 47.18823 | 1.66302E-04 | -4.75304E-06 | 9.68797E-08 | -1.16785E-09 |
| 12 | 0.40944 | -3.51364E-04 | -3.22505E-06 | 1.56822E-07 | -1.19092E-08 |
| 18 | -2.14701 | 4.57066E-05 | 8.65923E-06 | -6.3464E-07 | 2.42648E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.898 | mm | 0.0236 | printed | lens table of Example 1 lens table 6 in text.md |
| f_2 | focal length | position 2 | 11.177 | mm | 0.0447 | printed | lens table of Example 1 lens table 6 in text.md |
| f_3 | focal length | position 3 | 23.605 | mm | 0.0944 | printed | lens table of Example 1 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
