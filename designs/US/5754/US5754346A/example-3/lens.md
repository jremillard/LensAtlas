# Zoom lens, 11 elements, 1 to 14.88 mm, f/1.85 to 2.85

- lens: US5754346A/example-3
- source: US5754346A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.88
- f_number: 1.85 to 2.85
- half_field_deg: 34.9 to 2.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 1 to 14.88 mm at f/1.85 to 2.85, with a half field of 34.9 to
2.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.9 | 0.17 | 5.37 | 2.54 | 0.947024 |
| 2 | 6.17 | not given | not given | 3.76 | 0.76 | 1.31 | 3.199557 |
| 3 | 14.88 | 2.85 | 2.685 | 5.3 | 0.25 | 2.2 | 1.279197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.039 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.203 | 0.31 | air |  |
| 3 | 10.67 | 0.72 | 1.6968 / 55.5 | element 2 |
| 4 | -193.059 | 0.04 | air |  |
| 5 | 5.18 | 1.02 | 1.6968 / 55.5 | element 3 |
| 6 | 138.84 | d6 | air |  |
| 7 | 14.953 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.554 | 0.76 | air |  |
| 9 | -3.46 | 0.15 | 1.6968 / 55.5 | element 5 |
| 10 | 2.264 | 0.22 | air |  |
| 11 | 2.672 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 13.95 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 5.361 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -3.035 | 0.03 | air |  |
| 16 | -2.81 | 0.22 | 1.60342 / 38 | element 8 |
| 17 | -5.676 | d17 | air |  |
| 18 | 3.741 | 0.17 | 1.84666 / 23.8 | element 9 |
| 19 | 1.961 | 0.74 | 1.51823 / 59 | element 10 |
| 20 | -6.84 | 0.22 | air |  |
| 21 | 25.641 | 0.41 | 1.51823 / 59 | element 11 |
| 22 | -10.398 | 1.09 | air |  |
| 23 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000859691 | -2.9985E-03 | -1.31562E-04 | -6.55204E-05 | 3.93268E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.17 | mm | 0.0247 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 14.88 | mm | 0.0595 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
