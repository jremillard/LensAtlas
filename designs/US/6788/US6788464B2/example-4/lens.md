# Zoom lens, 16 elements, 28.93 to 101.47 mm, f/4.16 to 5.39

- lens: US6788464B2/example-4
- source: US6788464B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.93 to 101.47
- f_number: 4.16 to 5.39
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 16 elements and one aspheric surface. The focal length is 28.93 to 101.47 mm at f/4.16
to 5.39, with a half field of 36.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.93 | 4.16 | 36.8 | 2.33 | 14.86 | 0.81 | 9 | 38.132185 |
| 2 | 49.39 | not given | not given | 9.44 | 7.81 | 5.22 | 4.59 | 51.593509 |
| 3 | 101.47 | 5.39 | 12.05 | 26.94 | 1.61 | 7.85 | 1.96 | 53.790415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.101 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 64.957 | 6.85 | 1.622992 / 58.2 | element 2 |
| 3 | -475.558 | 0.2 | air |  |
| 4 | 39.273 | 5.36 | 1.712995 / 53.9 | element 3 |
| 5 | 103.251 | d5 | air |  |
| 6 | 82.467 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 13.021 | 4.71 | air |  |
| 8 | -49.608 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 48.465 | 0.19 | air |  |
| 10 | 23.685 | 3.23 | 1.84666 / 23.8 | element 6 |
| 11 | -51.132 | 0.46 | air |  |
| 12 | -29.985 | 1 | 1.772499 / 49.6 | element 7 |
| 13 | 169.279 | d13 | air |  |
| 14 | infinity | 0.39 | air | stop |
| 15 | 27.398 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 14.452 | 4.17 | 1.603112 / 60.6 | element 9 |
| 17 | -205.716 | 0.15 | air |  |
| 18 | 49.888 | 2 | 1.603112 / 60.6 | element 10 |
| 19 | -472.421 | d19 | air |  |
| 20 | 30.321 | 1.66 | 1.749497 / 35.3 | element 11 |
| 21 | 71.212 | 1.81 | air |  |
| 22 | -54.125 | 2.57 | 1.805181 / 25.4 | element 12 |
| 23 | -13.933 | 1 | 1.72342 / 38 | element 13 |
| 24 | 57.841 | d24 | air |  |
| 25 | 182.745 | 4 | 1.583126 / 59.4 | element 14 |
| 26 | -37.682 | 0.15 | air | asphere |
| 27 | 74.586 | 6.45 | 1.518229 / 58.9 | element 15 |
| 28 | -19.824 | 1.26 | air |  |
| 29 | -18.922 | 1.4 | 1.805181 / 25.4 | element 16 |
| 30 | -107.252 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | 1.10031E-05 | 1.14575E-08 | 2.70859E-10 | -7.37022E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.93 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.39 | mm | 0.198 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 101.47 | mm | 0.406 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
