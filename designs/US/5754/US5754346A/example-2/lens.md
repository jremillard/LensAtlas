# Zoom lens, 11 elements, 1 to 12.48 mm, f/1.85 to 2.61

- lens: US5754346A/example-2
- source: US5754346A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.48
- f_number: 1.85 to 2.61
- half_field_deg: 34.8 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 1 to 12.48 mm at f/1.85 to 2.61, with a half field of 34.8 to
3.2 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.85 | 34.8 | 0.17 | 4.55 | 1.84 | 0.950996 |
| 2 | 4.85 | not given | not given | 3.37 | 1.09 | 0.74 | 2.295998 |
| 3 | 12.48 | 2.61 | 3.2 | 4.74 | 0.25 | 1.4 | 1.100427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.449 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.129 | 0.25 | air |  |
| 3 | 8.956 | 0.83 | 1.6968 / 55.5 | element 2 |
| 4 | -71.603 | 0.04 | air |  |
| 5 | 4.802 | 0.91 | 1.6968 / 55.5 | element 3 |
| 6 | 43.875 | d6 | air |  |
| 7 | 11.125 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.414 | 0.62 | air |  |
| 9 | -3.537 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 2 | 0.22 | air |  |
| 11 | 2.472 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 17.515 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 6.4 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -3.231 | 0.11 | air |  |
| 16 | -2.231 | 0.22 | 1.60342 / 38 | element 8 |
| 17 | -2.984 | d17 | air |  |
| 18 | 3.942 | 0.17 | 1.84666 / 23.8 | element 9 |
| 19 | 1.97 | 0.74 | 1.51633 / 64.2 | element 10 |
| 20 | -6.18 | 0.22 | air |  |
| 21 | 66.671 | 0.41 | 1.48749 / 70.2 | element 11 |
| 22 | -6.079 | 1.09 | air |  |
| 23 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000906137 | -2.27319E-03 | 6.07584E-04 | 7.25925E-05 | 1.64596E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 4.85 | mm | 0.0194 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.48 | mm | 0.0499 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
