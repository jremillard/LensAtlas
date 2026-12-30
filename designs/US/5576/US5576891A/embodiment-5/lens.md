# Zoom lens, 7 elements, 39.131 to 101.809 mm, f/4.6

- lens: US5576891A/embodiment-5
- source: US5576891A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.131 to 101.809
- f_number: 4.6
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.131 to 101.809 mm at f/4.6, with a half field of 28.3
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.131 | 4.6 | 28.3 | 16.47 | 7.172523 |
| 2 | 63.102 | not given | not given | 7.85 | 31.805339 |
| 3 | 101.809 | not given | 12 | 2.5 | 71.581264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.404 | 2.06 | 1.60342 / 38.01 | element 1 |
| 2 | 24.519 | 2.26 | air |  |
| 3 | -16.526 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.017 | 0.13 | air |  |
| 5 | 19.014 | 4.84 | 1.58913 / 61.25 | element 3 |
| 6 | -18.425 | 0.1 | air |  |
| 7 | 49.279 | 3.34 | 1.58913 / 61.25 | element 4, asphere |
| 8 | -21.326 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -42.342 | 2.83 | 1.702 / 40.2 | element 5 |
| 11 | -19.183 | 2.74 | air |  |
| 12 | -17.728 | 1.5 | 1.7725 / 49.62 | element 6 |
| 13 | -146.802 | 3.62 | air |  |
| 14 | -16.287 | 1.5 | 1.48749 / 70.44 | element 7 |
| 15 | -37.425 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -11.998 | -1.42448E-05 | -3.64309E-08 | -3.68864E-09 | 1.53652E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.131 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63.102 | mm | 0.252 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.809 | mm | 0.407 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
