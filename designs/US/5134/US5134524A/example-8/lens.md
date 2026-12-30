# Zoom lens, 11 elements, 1 to 5.57 mm, f/1.8 to 2.4

- lens: US5134524A/example-8
- source: US5134524A
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.57
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 11
elements and one aspheric surface. The focal length is 1 to 5.57 mm at f/1.8 to 2.4, with a half
field of 24.55 to 4.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.22 | 1.27 | 0.67 | 0.930459 |
| 2 | 2.51 | not given | not given | 1.96 | 0.53 | 0.48 | 1.118818 |
| 3 | 5.57 | 2.4 | 4.7 | 2.99 | 0.1 | 0.96 | 0.640732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.13 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.702 | 0.526 | 1.51633 / 64.1 | element 2 |
| 3 | -10.679 | 0.021 | air |  |
| 4 | 2.925 | 0.354 | 1.65844 / 50.9 | element 3 |
| 5 | 9.619 | d5 | air |  |
| 6 | 41.703 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 0.806 | 0.23 | air |  |
| 8 | -0.955 | 0.086 | 1.51823 / 59 | element 5 |
| 9 | 1.295 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | -3.49 | d10 | air |  |
| 11 | infinity | 0.09 | air | stop |
| 12 | 4.396 | 0.333 | 1.6968 / 55.5 | element 7 |
| 13 | -1.8 | 0.066 | air |  |
| 14 | -1.383 | 0.086 | 1.80518 / 25.4 | element 8 |
| 15 | -3.529 | 0.016 | air |  |
| 16 | 1.871 | 0.161 | 1.51633 / 64.1 | element 9 |
| 17 | 6.281 | d17 | air |  |
| 18 | 3.08 | 0.086 | 1.84666 / 23.9 | element 10 |
| 19 | 1.467 | 0.024 | air |  |
| 20 | 1.61 | 0.462 | 1.62299 / 58.1 | element 11 |
| 21 | -1.903 | 0.537 | air | asphere |
| 22 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | 7.957E-02 | -3.245E-02 | 2.874E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 2.51 | mm | 0.01 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 5.57 | mm | 0.0223 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
