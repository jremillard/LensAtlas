# Zoom lens, 7 elements, 5.51 to 15.86 mm, f/2.6 to 4.84

- lens: US7782544B2/embodiment-3
- source: US7782544B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.51 to 15.86
- f_number: 2.6 to 4.84
- half_field_deg: 31.1 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.51 to 15.86 mm
at f/2.6 to 4.84, with a half field of 31.1 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.51 | 2.6 | 31.1 | 13.38 | 3.84 | 2.97 | 1.653104 |
| 2 | 9.4 | not given | not given | 5.17 | 9.7 | 2.47 | 1.65427 |
| 3 | 15.86 | 4.84 | 11.8 | 0.5 | 18.71 | 1.53 | 1.628975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.211 | 1.6 | 1.80238 / 40.7 | element 1 |
| 2 | 4.687 | 1.76 | air | asphere |
| 3 | 9.061 | 2.22 | 1.84666 / 23.9 | element 2 |
| 4 | 33.467 | d4 | air |  |
| 5 | 4.807 | 1.94 | 1.80238 / 40.7 | element 3, asphere |
| 6 | 621.641 | 0.52 | 1.68893 / 31.1 | element 4 |
| 7 | 4.092 | 1.8 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 15.903 | 0.45 | 1.80518 / 25.4 | element 5 |
| 10 | 6.101 | 1.6 | 1.6691 / 55.4 | element 6 |
| 11 | -16.805 | d11 | air |  |
| 12 | 10.37 | 1.33 | 1.58313 / 59.4 | element 7 |
| 13 | 54.046 | d13 | air |  |
| 14 | infinity | 2.61 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0131 | 2.9121E-04 | 3.8572E-08 | 1.0418E-07 | -3.4665E-09 |
| 5 | -0.35341 | -3.5794E-05 | -5.9201E-06 | 6.2449E-07 | -9.4779E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.51 | mm | 0.022 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 15.86 | mm | 0.0634 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
