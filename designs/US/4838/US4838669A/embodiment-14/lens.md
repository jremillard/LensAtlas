# Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-14
- source: US4838669A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 4.5 to 5.6
- half_field_deg: 30.95 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 36 to 67.9 mm at f/4.5 to 5.6, with a half
field of 30.95 to 17.65 degrees. The table gives 3 positions.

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
| 1 | 36 | 4.5 | 30.95 | 10.778 | 6.998493 |
| 2 | 50 | not given | not given | 5.548 | 20.529896 |
| 3 | 67.9 | 5.6 | 17.65 | 2.003 | 37.829533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.504 | 2 | 1.744 / 44.73 | element 1 |
| 2 | 34.663 | 2.5 | air |  |
| 3 | -18.065 | 1.8 | 1.72825 / 28.46 | element 2 |
| 4 | infinity | 1.6 | air |  |
| 5 | 6442.816 | 3.37 | 1.59551 / 39.21 | element 3 |
| 6 | -37.902 | 0.16 | air |  |
| 7 | 37.266 | 3.5 | 1.55963 / 61.17 | element 4 |
| 8 | -20.105 | 0.53 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 774.053 | 4.12 | 1.51454 / 54.69 | element 5 |
| 11 | -16.899 | 0.34 | air | asphere |
| 12 | -23.288 | 2.18 | 1.72916 / 54.68 | element 6 |
| 13 | 128.621 | 5 | air |  |
| 14 | -11.43 | 1.86 | 1.72916 / 54.68 | element 7 |
| 15 | -25.669 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.0296E-05 | 5.3877E-08 | 1.0126E-09 |
| 11 | 0 | -1.3518E-05 | 8.8531E-08 | -1.8306E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
