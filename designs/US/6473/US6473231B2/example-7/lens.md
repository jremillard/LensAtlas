# Zoom lens, 15 elements, 1 to 11.82 mm, f/1.66 to 2.85

- lens: US6473231B2/example-7
- source: US6473231B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.82
- f_number: 1.66 to 2.85
- half_field_deg: 29.2 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 15 elements and 3 aspheric surfaces. The focal length is 1 to
11.82 mm at f/1.66 to 2.85, with a half field of 29.2 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 29.2 | 0.18 | 4.87 | 1.57 | 1.054726 |
| 2 | 5.26 | not given | not given | 3.71 | 1.34 | 0.83 | 1.809232 |
| 3 | 11.82 | 2.85 | 2.7 | 4.71 | 0.34 | 1.57 | 1.064373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.925 | 0.29 | 1.84666 / 23.8 | element 1 |
| 2 | 5.595 | 1.12 | 1.48749 / 70.2 | element 2 |
| 3 | -43.779 | 0.04 | air |  |
| 4 | 5.26 | 0.75 | 1.696797 / 55.5 | element 3 |
| 5 | 19.736 | d5 | air |  |
| 6 | 8.248 | 0.18 | 1.882997 / 40.8 | element 4 |
| 7 | 1.49 | 0.64 | air |  |
| 8 | -3.502 | 0.14 | 1.834807 / 42.7 | element 5 |
| 9 | -108.997 | 0.1 | air |  |
| 10 | 2.62 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -4.432 | 0.05 | air |  |
| 12 | -3.132 | 0.14 | 1.804 / 46.6 | element 7 |
| 13 | 4.496 | d13 | air |  |
| 14 | infinity | 0.96 | air | stop |
| 15 | -3.797 | 0.27 | 1.6779 / 55.3 | element 8, asphere |
| 16 | 5.698 | 0.48 | 1.761821 / 26.5 | element 9 |
| 17 | -8.672 | 0.16 | air |  |
| 18 | 9.112 | 0.17 | 1.84666 / 23.8 | element 10 |
| 19 | 4.683 | 0.02 | air |  |
| 20 | 5.105 | 0.43 | 1.48749 / 70.2 | element 11 |
| 21 | -1309.349 | 0.16 | air |  |
| 22 | 8.305 | 0.5 | 1.58913 / 61.2 | element 12 |
| 23 | -9.804 | d23 | air | asphere |
| 24 | 5.88 | 0.59 | 1.583126 / 59.4 | element 13, asphere |
| 25 | -10.117 | 0.05 | air |  |
| 26 | 5.327 | 0.18 | 1.84666 / 23.8 | element 14 |
| 27 | 2.419 | 0.89 | 1.48749 / 70.2 | element 15 |
| 28 | -9.512 | 0.46 | air |  |
| 29 | infinity | 0.32 | 1.51633 / 64.2 |  |
| 30 | infinity | 0.32 | 1.55232 / 63.4 |  |
| 31 | infinity | 0.17 | 1.55671 / 58.6 |  |
| 32 | infinity | 3.19 | 1.58913 / 61.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.837349 | -4.62595E-03 | -9.58087E-04 | 3.38343E-05 |
| 23 | 15.6127 | 2.87554E-03 | 1.34138E-04 | 5.55133E-05 |
| 24 | 0.25342 | -2.12625E-03 | 1.63471E-04 | -1.34379E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 5.26 | mm | 0.021 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 11.82 | mm | 0.0473 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
