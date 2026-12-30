# Zoom projection lens, 12 elements, 48.508 to 62.24 mm, f/1.8 to 2.2

- lens: US6285509B1/example-12
- source: US6285509B1
- example: Example 12, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.508 to 62.24
- f_number: 1.8 to 2.2
- half_field_deg: 13.05 to 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus
having the same". It has 12 elements and 2 aspheric surfaces. The focal length is 48.508 to 62.24 mm
at f/1.8 to 2.2, with a half field of 13.05 to 10.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.508 | 1.8 | 13.05 | 17.86 | 2.23 | 17.76 | 1.21 | 9.824097 |
| 2 | not given | not given | not given | 10 | 3.8 | 14.48 | 10.77 | 9.627279 |
| 3 | 62.24 | 2.2 | 10.45 | 2.15 | 6.56 | 9.51 | 20.84 | 9.322214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.479 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 35.542 | 23.71 | air |  |
| 3 | -151.084 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | 56.459 | 1.77 | air |  |
| 5 | 55.368 | 5.45 | 1.80518 / 25.4 | element 3 |
| 6 | 83.102 | d6 | air |  |
| 7 | 81.106 | 8.31 | 1.7859 / 44.2 | element 4 |
| 8 | -453.504 | 27.49 | air |  |
| 9 | 62.681 | 9.26 | 1.834 / 37.2 | element 5 |
| 10 | -42.913 | 1.8 | 1.84665 / 23.8 | element 6 |
| 11 | infinity | d11 | air | stop |
| 12 | -145.867 | 1.7 | 1.58144 / 40.8 | element 7 |
| 13 | 57.174 | d13 | air |  |
| 14 | -44.352 | 2 | 1.6727 / 32.1 | element 8 |
| 15 | 199.293 | 0.42 | air |  |
| 16 | 270.11 | 9.84 | 1.7725 / 49.6 | element 9 |
| 17 | -51.072 | 5.18 | air |  |
| 18 | -36.882 | 2.6 | 1.68893 / 31.1 | element 10 |
| 19 | -45.325 | 3.64 | air |  |
| 20 | 433.887 | 9.16 | 1.6968 / 55.5 | element 11 |
| 21 | -91.944 | d21 | air |  |
| 22 | 90.765 | 10.49 | 1.49171 / 57.4 | element 12 |
| 23 | -232.974 | 14 | air | asphere |
| 24 | infinity | 45 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.50264e-05 | 6.06193E-07 | 7.46606E-11 | 7.71536E-14 | -1.12405E-17 |
| 23 | -0.0128036 | 5.09749E-07 | 5.33821E-10 | -6.16053E-13 | 4.24068E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.508 | mm | 0.194 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 62.24 | mm | 0.249 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent's k is the conic constant K itself: with k as 1 + K the light on the axis would be
  spread four to fourteen times as far.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The table of the spaces prints other focal lengths, 48.33, 56.32 and 62.80. They are the same as
  for example 11, so they seem to be copied from there.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 48.2777), `f_3`
  (calculated 61.8959). The patent means something else, or the number was misread.
