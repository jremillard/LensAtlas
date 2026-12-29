# Zoom lens, 13 elements, 1 to 12.61 mm, f/1.85 to 2.85

- lens: US5739961A/example-23
- source: US5739961A
- example: Example 23, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.61
- f_number: 1.85 to 2.85
- half_field_deg: 34.85 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and one
aspheric surface. The focal length is 1 to 12.61 mm at f/1.85 to 2.85, with a half field of 34.85 to
3.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.85 | 0.18 | 4.51 | 1.53 | 0.921097 |
| 2 | 3.85 | not given | not given | 2.71 | 1.45 | 0.73 | 2.250891 |
| 3 | 12.61 | 2.85 | 3.15 | 4.4 | 0.28 | 1.72 | 0.755855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.588 | 0.263 | 1.84666 / 23.8 | element 1 |
| 2 | 5.415 | 1.236 | 1.51742 / 52.4 | element 2 |
| 3 | -12.82 | 0.043 | air |  |
| 4 | 15.531 | 0.655 | 1.60342 / 38 | element 3 |
| 5 | -18.573 | 0.043 | air |  |
| 6 | 4.809 | 0.879 | 1.60342 / 38 | element 4 |
| 7 | -1056.154 | d7 | air |  |
| 8 | 6.484 | 0.175 | 1.7725 / 49.6 | element 5 |
| 9 | 1.119 | 0.624 | air |  |
| 10 | -2.148 | 0.153 | 1.6968 / 55.5 | element 6 |
| 11 | 2.789 | 0.043 | air |  |
| 12 | 2.45 | 0.438 | 1.84666 / 23.8 | element 7 |
| 13 | -17.004 | d13 | air |  |
| 14 | infinity | 0.328 | air | stop |
| 15 | 5.73 | 0.657 | 1.63854 / 55.4 | element 8 |
| 16 | -5.9 | 0.032 | air |  |
| 17 | 3.687 | 0.701 | 1.56732 / 42.8 | element 9 |
| 18 | -42.033 | 0.127 | air |  |
| 19 | -4.753 | 0.175 | 1.69895 / 30.1 | element 10 |
| 20 | 6.318 | d20 | air |  |
| 21 | 3.747 | 0.175 | 1.84666 / 23.8 | element 11, asphere |
| 22 | 1.883 | 0.854 | 1.51633 / 64.2 | element 12 |
| 23 | -5.485 | 0.032 | air |  |
| 24 | 6.441 | 0.547 | 1.51633 / 64.2 | element 13 |
| 25 | -9.142 | 1.095 | air |  |
| 26 | infinity | 1.095 | 1.51633 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|
| 21 | 0.00000000005836 | 1.783E-08 | 3.974E-08 | 3.177E-07 | 7.568E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 23 in text.md |
| f_2 | focal length | position 2 | 3.85 | mm | 0.0154 | printed | lens table of Example 23 in text.md |
| f_3 | focal length | position 3 | 12.61 | mm | 0.0504 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
