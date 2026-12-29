# Zoom lens, 11 elements, 39.319 to 193.303 mm, f/4.96 to 14.76

- lens: US6433940B1/embodiment-4
- source: US6433940B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.319 to 193.303
- f_number: 4.96 to 14.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.319 to 193.303 mm at f/4.96 to 14.76. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.3194 | 4.96 | not given | 3.67904 | 12.35828 | 8.28699 |
| 2 | 80.13121 | 8.1 | not given | 12.48341 | 5.7833 | 30.87775 |
| 3 | 193.30266 | 14.76 | not given | 20.98 | 0.5 | 86.83828 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.3477 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -54.715 | 0.2 | air |  |
| 3 | 25.5347 | 2.4505 | 1.497 / 81.54 | element 2 |
| 4 | -127.2069 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.7002 | 1 | 1.7725 / 49.6 | element 3 |
| 7 | 8.7781 | 3.3498 | 1.69895 / 30.13 | element 4 |
| 8 | -72.9099 | 0.2 | air |  |
| 9 | 29.3486 | 3.1237 | 1.58913 / 61.28 | element 5 |
| 10 | -19.2291 | 0.7122 | air | asphere |
| 11 | -27.2785 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 26.3908 | 3.63 | 1.6968 / 55.53 | element 7 |
| 13 | -14.785 | d13 | air |  |
| 14 | -39.6276 | 0.25 | 1.53416 / 40.99 | element 8, asphere |
| 15 | -49.3489 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 44.1627 | 0.1 | air |  |
| 17 | 33.3027 | 3.559 | 1.80518 / 25.42 | element 10 |
| 18 | -189.4038 | 4.5556 | air |  |
| 19 | -14.572 | 1.5 | 1.6968 / 55.53 | element 11 |
| 20 | -317.8457 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.0859 | 7.1654E-05 | 2.9034E-07 | -2.2409E-09 | -1.9366E-10 |
| 14 | -5.2953 | 3.2462E-05 | 1.2152E-07 | -1.8474E-09 | 1.7629E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3194 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 80.13121 | mm | 0.321 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 193.30266 | mm | 0.773 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
