# Zoom lens, 11 elements, 5.946 to 57.82 mm, f/3.02 to 2.98

- lens: US6587281B2/embodiment-5
- source: US6587281B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.946 to 57.82
- f_number: 3.02 to 2.98
- half_field_deg: 30.93 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
11 elements and 2 aspheric surfaces. The focal length is 5.946 to 57.82 mm at f/3.02 to 2.98, with a
half field of 30.93 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.946 | 3.02 | 30.93 | 0.05 | 23.7 | 6.28 | 3.41 |
| 2 | 17.926 | 3.01 | not given | 13.8 | 9.94 | 3.16 | 6.55 |
| 3 | 57.82 | 2.98 | 3.3 | 22.76 | 1 | 5.55 | 4.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.691 | 1.09 | 1.84666 / 23.78 | element 1 |
| 2 | 29.532 | 9.27 | 1.6968 / 55.53 | element 2 |
| 3 | 279.317 | 0.1 | air |  |
| 4 | 30.637 | 5.62 | 1.72916 / 54.68 | element 3 |
| 5 | 75.171 | d5 | air |  |
| 6 | 21.286 | 1.02 | 1.8061 / 40.92 | element 4 |
| 7 | 8.351 | 6 | air |  |
| 8 | -12.326 | 1.06 | 1.64 / 60.07 | element 5 |
| 9 | 10.569 | 2.67 | 1.84666 / 23.78 | element 6 |
| 10 | 45.176 | d10 | air |  |
| 11 | infinity | 0.87 | air | stop |
| 12 | 9.53 | 1.97 | 1.58913 / 61.25 | element 7, asphere |
| 13 | -83.491 | 1.36 | air |  |
| 14 | 6.084 | 1.55 | 1.6516 / 58.55 | element 8 |
| 15 | 9.111 | 1.04 | 1.84666 / 23.78 | element 9 |
| 16 | 4.439 | d16 | air |  |
| 17 | -21.013 | 0.96 | 1.80518 / 25.42 | element 10 |
| 18 | -208.853 | 0.1 | air |  |
| 19 | 8.721 | 2.79 | 1.58913 / 61.25 | element 11, asphere |
| 20 | -15.816 | d20 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.49 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 2.004 | -4.14579E-04 | -6.98863E-06 | -2.40722E-07 |
| 19 | 0.489 | -4.55746E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.946 | mm | 0.0238 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 17.926 | mm | 0.0717 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 57.82 | mm | 0.231 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
