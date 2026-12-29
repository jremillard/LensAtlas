# Zoom lens, 14 elements, 1 to 6.76 mm, f/2.45 to 3.39

- lens: US6931207B2/example-6
- source: US6931207B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.76
- f_number: 2.45 to 3.39
- half_field_deg: 37.1 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 6.76 mm at f/2.45 to 3.39, with
a half field of 37.1 to 6.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.45 | 37.1 | 0.2 | 2.96 | 0.41 | 1.1139 |
| 2 | 2.21 | not given | not given | 2 | 1.4 | 1.71 | 1.177084 |
| 3 | 6.76 | 3.39 | 6.4 | 4.46 | 0.35 | 3.64 | 0.8595957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.373 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.321 | 0.72 | 1.603112 / 60.6 | element 2 |
| 3 | 60.225 | 0.03 | air |  |
| 4 | 6.229 | 0.43 | 1.603112 / 60.6 | element 3 |
| 5 | 19.667 | d5 | air |  |
| 6 | 8.261 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.31 | 0.62 | air |  |
| 8 | -7.767 | 0.12 | 1.712995 / 53.9 | element 5 |
| 9 | 2.874 | 0.18 | air |  |
| 10 | 4.28 | 0.43 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -3.407 | 0.06 | air | asphere |
| 12 | -2.237 | 0.12 | 1.882997 / 40.8 | element 7 |
| 13 | -7.136 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.448 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -22.067 | 0.54 | 1.647689 / 33.8 | element 9 |
| 17 | 1.292 | 0.19 | air |  |
| 18 | 10.762 | 0.11 | 1.60342 / 38 | element 10 |
| 19 | 1.382 | 0.62 | 1.496999 / 81.5 | element 11 |
| 20 | -3.599 | 0.27 | air |  |
| 21 | 2.462 | 0.41 | 1.43387 / 95.1 | element 12 |
| 22 | -19.831 | d22 | air |  |
| 23 | 3.293 | 0.38 | 1.77249 / 49.6 | element 13 |
| 24 | -11.26 | 0.12 | 1.84666 / 23.9 | element 14 |
| 25 | 32.531 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.36901 | 2.48109E-02 | -9.68342E-03 | 3.45879E-03 | -1.21645E-02 |
| 11 | 1.26563 | 4.66823E-04 | -5.96445E-03 | -1.03149E-02 | -1.44692E-03 |
| 15 | -0.468634 | -7.76053E-03 | 7.44031E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 2.21 | mm | 0.00884 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 6.76 | mm | 0.027 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 6.78736). The
  printed spaces are rounded, and the values change quickly with them.
