# Zoom lens, 12 elements, 4.97 to 68.48 mm, f/1.85 to 3

- lens: US7782544B2/embodiment-2
- source: US7782544B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.97 to 68.48
- f_number: 1.85 to 3
- half_field_deg: 28.05 to 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and one aspheric surface. The focal length is 4.97 to 68.48
mm at f/1.85 to 3, with a half field of 28.05 to 2.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.97 | 1.85 | 28.05 | 0.55 | 19.59 | 5.87 | 6.21 | 1.057795 |
| 2 | 50.24 | not given | not given | 18.49 | 1.65 | 5.33 | 6.75 | 1.047163 |
| 3 | 68.48 | 3 | 2.2 | 19.43 | 0.71 | 9.23 | 2.86 | 1.049961 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.681 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 23.079 | 4.21 | 1.6968 / 55.5 | element 2 |
| 3 | 3595.56 | 0.17 | air |  |
| 4 | 20.843 | 2.68 | 1.6968 / 55.5 | element 3 |
| 5 | 47.982 | d5 | air |  |
| 6 | 26.306 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 5.713 | 2.62 | air |  |
| 8 | -14.648 | 0.6 | 1.834 / 37.2 | element 5 |
| 9 | 22.013 | 0.54 | air |  |
| 10 | 13.116 | 2.5 | 1.92286 / 18.9 | element 6 |
| 11 | -13.116 | 0.2 | air |  |
| 12 | -10.22 | 0.6 | 1.7495 / 35.3 | element 7 |
| 13 | 56.363 | d13 | air |  |
| 14 | 12.194 | 2.2 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -78.656 | 1.36 | air |  |
| 16 | infinity | 3.41 | air | stop |
| 17 | 22.092 | 0.65 | 1.92286 / 18.9 | element 9 |
| 18 | 9.687 | 0.33 | air |  |
| 19 | 16.3 | 1.5 | 1.48749 / 70.2 | element 10 |
| 20 | -55.16 | d20 | air |  |
| 21 | 14.157 | 2.3 | 1.744 / 44.8 | element 11 |
| 22 | -14.157 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -55.529 | d23 | air |  |
| 24 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -1.3677 | -3.5421E-07 | -2.6458E-07 | 1.2147E-08 | -1.1268E-10 | -1.33342E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.97 | mm | 0.0199 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50.24 | mm | 0.201 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68.48 | mm | 0.274 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
