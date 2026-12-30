# Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-10
- source: US5786944A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 4.544 | 15.937 | 29.008141 |
| 2 | 120 | 5.2 | not given | 22.677 | 6.779 | 44.516281 |
| 3 | 158 | 5.7 | not given | 28.662 | 1 | 64.220052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.41 | 10 | 1.6223 / 53.11 | element 1, asphere |
| 2 | -361.92 | 6.7 | air |  |
| 3 | -113.705 | 1.44 | 1.84666 / 23.82 | element 2 |
| 4 | 107.861 | d4 | air |  |
| 5 | -30.717 | 1.2 | 1.80741 / 31.59 | element 3, asphere |
| 6 | -271.463 | 4.9 | air |  |
| 7 | -181.809 | 2.67 | 1.6228 / 56.88 | element 4 |
| 8 | -15.642 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 176.488 | 1.97 | 1.75 / 25.14 | element 5, asphere |
| 11 | -22.454 | 0.53 | air |  |
| 12 | -17.238 | 0.85 | 1.85 / 40.04 | element 6 |
| 13 | 62.248 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 6.9127E-09 | -5.6365E-10 | 1.1704E-12 | 1.9276E-14 | -6.8161E-17 |
| 5 | 0.1 | -5.2915E-05 | 2.1093E-07 | -1.6873E-08 | 3.1014E-10 | -2.3164E-12 |
| 10 | 1 | -2.0483E-05 | 9.6091E-08 | 1.156E-08 | -2.1519E-10 | 2.1269E-12 |
| 13 | 1 | -5.3625E-05 | 6.7444E-07 | -1.6134E-08 | 3.6475E-10 | -2.6644E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
