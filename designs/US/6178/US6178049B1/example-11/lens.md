# Zoom lens, 14 elements, 1 to 15.53 mm, f/1.65 to 2.65

- lens: US6178049B1/example-11
- source: US6178049B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.53
- f_number: 1.65 to 2.65
- half_field_deg: 27.95 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 1 to 15.53 mm at f/1.65 to 2.65, with a half field of 27.95 to
1.95 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.18 | 7.06 | 3.13 | 0.269092 |
| 2 | 7.46 | not given | not given | 5.86 | 1.38 | 2.18 | 1.217671 |
| 3 | 15.53 | 2.65 | 1.95 | 6.94 | 0.3 | 3.15 | 0.248749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.255 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 6.913 | 0.92 | 1.603112 / 60.7 | element 2 |
| 3 | -360.605 | 0.04 | air |  |
| 4 | 6.814 | 0.58 | 1.712995 / 53.8 | element 3 |
| 5 | 20.071 | d5 | air |  |
| 6 | 11.811 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.523 | 0.62 | air |  |
| 8 | -4.581 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 10.887 | 0.14 | air |  |
| 10 | 3.642 | 0.48 | 1.84666 / 23.8 | element 6 |
| 11 | -6.095 | 0.01 | air |  |
| 12 | -6.929 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 18.541 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 46.905 | 0.18 | 1.603112 / 60.7 | element 8 |
| 16 | 3.987 | 0.44 | air |  |
| 17 | -5.638 | 0.27 | 1.60342 / 38 | element 9 |
| 18 | -4.303 | 0.04 | air |  |
| 19 | 4.653 | 0.87 | 1.60342 / 38 | element 10 |
| 20 | -4.356 | 0.18 | 1.805181 / 25.4 | element 11 |
| 21 | -9.396 | d21 | air |  |
| 22 | 4.019 | 0.81 | 1.48749 / 70.2 | element 12 |
| 23 | -6.241 | 0.03 | air |  |
| 24 | -14.229 | 0.18 | 1.84666 / 23.8 | element 13 |
| 25 | 8.079 | 0.04 | air |  |
| 26 | 7.167 | 0.65 | 1.48749 / 70.2 | element 14 |
| 27 | -4.952 | 0.35 | air | asphere |
| 28 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 29 | infinity | 0.71 | air |  |
| 30 | infinity | 0.14 | 1.55 / 60 |  |
| 31 | infinity | 0.28 | 1.52 / 69 |  |
| 32 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 33 | infinity | 0.1 | 1.55 / 60 |  |
| 34 | infinity | 0.14 | 1.51633 / 64.2 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | -11.42 | -2.587E-03 | 1.357E-03 | 2.224E-05 | -2.53E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 7.46 | mm | 0.0298 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 15.53 | mm | 0.0621 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
