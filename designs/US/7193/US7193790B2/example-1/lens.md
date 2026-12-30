# Zoom lens, 9 elements, 5.8 to 27.56 mm, f/2.88 to 4.76

- lens: US7193790B2/example-1
- source: US7193790B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 27.56
- f_number: 2.88 to 4.76
- half_field_deg: 31.2 to 7.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 5.8 to 27.56 mm
at f/2.88 to 4.76, with a half field of 31.2 to 7.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.88 | 31.2 | 0.4 | 15.19 | 5.99 | 0.796571 |
| 2 | 20.97 | not given | not given | 13.37 | 2.03 | 10.44 | 3.479679 |
| 3 | 27.56 | 4.76 | 7.4 | 14.9 | 0.9 | 14.52 | 2.772557 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.791 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 21.383 | 3 | 1.696797 / 55.5 | element 2 |
| 3 | -655.389 | d3 | air |  |
| 4 | 53.14 | 0.65 | 1.882997 / 40.8 | element 3 |
| 5 | 6.495 | 2.62 | air |  |
| 6 | -22.629 | 0.6 | 1.696797 / 55.5 | element 4 |
| 7 | 26.474 | 0.6 | air |  |
| 8 | 14.047 | 1.7 | 1.84666 / 23.9 | element 5 |
| 9 | 7035.019 | d9 | air |  |
| 10 | infinity | -0.5 | air | stop |
| 11 | 7.423 | 2.3 | 1.58913 / 61.1 | element 6, asphere |
| 12 | -18.799 | 0.1 | air | asphere |
| 13 | 4.623 | 1.7 | 1.48749 / 70.2 | element 7 |
| 14 | 11.276 | 1.1 | 1.84666 / 23.9 | element 8 |
| 15 | 3.468 | d15 | air |  |
| 16 | 10.807 | 2 | 1.7433 / 49.3 | element 9, asphere |
| 17 | 103.972 | 1.38 | air |  |
| 18 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.36 | air |  |
| 20 | infinity | 0.58 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.321855 | -1.91029E-04 | -3.9465E-06 | 7.12847E-07 | 6.63382E-08 |
| 12 | 0 | 4.52627E-04 | 9.42567E-07 | 1.67443E-06 | 0 |
| 16 | 0 | 1.1249E-05 | 5.9262E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 20.97 | mm | 0.0839 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 27.56 | mm | 0.11 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
