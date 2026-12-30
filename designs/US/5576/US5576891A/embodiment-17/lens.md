# Zoom lens, 7 elements, 39.111 to 101.625 mm, f/4.6

- lens: US5576891A/embodiment-17
- source: US5576891A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.111 to 101.625
- f_number: 4.6
- half_field_deg: 14.2 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.111 to 101.625 mm at f/4.6, with a half field of 14.2 to
6 degrees. The table gives 3 positions.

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
| 1 | 39.111 | 4.6 | 14.2 | 16.62 | 7.470839 |
| 2 | 63.071 | not given | not given | 7.9 | 32.371216 |
| 3 | 101.625 | not given | 6 | 2.5 | 72.437585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.434 | 1.93 | 1.62004 / 36.3 | element 1 |
| 2 | 29.812 | 1.48 | air |  |
| 3 | -16.482 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 34.436 | 0.08 | air |  |
| 5 | 33.546 | 4.55 | 1.58913 / 61.25 | element 3 |
| 6 | -20.634 | 0.1 | air | asphere |
| 7 | 48.596 | 3.69 | 1.48749 / 70.44 | element 4 |
| 8 | -15.531 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -44.818 | 3.32 | 1.7859 / 43.93 | element 5 |
| 11 | -20.513 | 2.96 | air | asphere |
| 12 | -16.172 | 1.5 | 1.713 / 53.94 | element 6 |
| 13 | -236.177 | 3.22 | air |  |
| 14 | -19.693 | 1.5 | 1.48749 / 70.44 | element 7 |
| 15 | -49.421 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2.31778 | 1.06903E-05 | 6.20699E-08 | 4.9744E-09 | -2.49701E-11 |
| 11 | 0.10626 | -4.09542E-06 | 7.25357E-08 | -1.11384E-09 | 4.30934E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.111 | mm | 0.156 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 63.071 | mm | 0.252 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 101.625 | mm | 0.407 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
