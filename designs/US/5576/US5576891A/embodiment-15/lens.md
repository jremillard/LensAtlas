# Zoom lens, 7 elements, 39.097 to 101.568 mm, f/4.6

- lens: US5576891A/embodiment-15
- source: US5576891A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.097 to 101.568
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.097 to 101.568 mm at f/4.6, with a half field of 28.4
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.097 | 4.6 | 28.4 | 16.62 | 7.329651 |
| 2 | 63.043 | not given | not given | 7.9 | 32.210879 |
| 3 | 101.568 | not given | 12 | 2.5 | 72.239259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.157 | 2.04 | 1.60342 / 38.01 | element 1 |
| 2 | 26.685 | 2.28 | air |  |
| 3 | -16.39 | 1.5 | 1.883 / 40.98 | element 2 |
| 4 | 22.578 | 4.71 | 1.58913 / 61.25 | element 3 |
| 5 | -20.297 | 0.1 | air |  |
| 6 | 40.826 | 3.58 | 1.58913 / 61.25 | element 4 |
| 7 | -19.274 | 0.5 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -45.164 | 2.91 | 1.702 / 40.2 | element 5 |
| 10 | -19.117 | 2.55 | air |  |
| 11 | -17.7 | 1.5 | 1.7725 / 49.62 | element 6 |
| 12 | -162.689 | 3.62 | air |  |
| 13 | -16.374 | 1.5 | 1.48749 / 70.44 | element 7 |
| 14 | -38.481 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.37089 | -3.30665E-06 | -8.86343E-08 | 2.87098E-09 | -2.5685E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.097 | mm | 0.156 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 63.043 | mm | 0.252 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 101.568 | mm | 0.406 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
