# Zoom lens, 6 elements, 28.84 to 77.6 mm

- lens: US6781769B2/embodiment-3
- source: US6781769B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 77.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 28.84 to 77.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | not given | not given | 3.32 | 10.3 | 6.70047 |
| 2 | 52.9 | not given | not given | 4 | 4.29 | 28.445226 |
| 3 | 77.6 | not given | not given | 3.04 | 2 | 50.753218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38 | 2 | 1.52542 / 55.78 | element 1 |
| 2 | -38.411 | d2 | air | asphere |
| 3 | -11.589 | 1 | 1.8061 / 40.92 | element 2 |
| 4 | -59.753 | 0.2 | air |  |
| 5 | 14.307 | 4.18 | 1.48749 / 70.23 | element 3 |
| 6 | -27.681 | 0.51 | air |  |
| 7 | 55.773 | 2.17 | 1.58313 / 59.38 | element 4 |
| 8 | -17.4 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -62.811 | 2.53 | 1.58423 / 30.49 | element 5, asphere |
| 11 | -36.37 | 4.53 | air | asphere |
| 12 | -9 | 1.4 | 1.741 / 52.64 | element 6 |
| 13 | -38.62 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.6768E-05 | -2.5018E-07 | 3.6832E-09 | -5.1894E-11 |
| 8 | 0 | 1.7782E-04 | -2.6727E-07 | -8.0708E-09 | 0 |
| 10 | 0 | 1.7744E-04 | -4.6702E-06 | 1.0962E-07 | -4.7833E-10 |
| 11 | 0 | 5.1801E-05 | -1.3158E-06 | -1.1327E-08 | 5.1146E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
