# Zoom lens, 10 elements, 1 to 12.42 mm, f/1.85 to 2.6

- lens: US5754346A/example-4
- source: US5754346A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.42
- f_number: 1.85 to 2.6
- half_field_deg: 34.8 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 1 to 12.42 mm at f/1.85 to 2.6, with a half field of 34.8 to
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.8 | 0.17 | 4.46 | 1.9 | 0.9189 |
| 2 | 5.78 | not given | not given | 3.37 | 0.53 | 0.91 | 2.639854 |
| 3 | 12.42 | 2.6 | 3.2 | 4.74 | 0.26 | 1.57 | 0.885477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.706 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 5.714 | 0.32 | air |  |
| 3 | 9.95 | 0.74 | 1.6968 / 55.5 | element 2 |
| 4 | -132.678 | 0.04 | air |  |
| 5 | 4.723 | 0.98 | 1.6968 / 55.5 | element 3 |
| 6 | 91.165 | d6 | air |  |
| 7 | 12.228 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.477 | 0.57 | air |  |
| 9 | -3.491 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 2.001 | 0.22 | air |  |
| 11 | 2.48 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 15.996 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 5.325 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -6.105 | d15 | air |  |
| 16 | 3.998 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 1.916 | 0.74 | 1.51633 / 64.2 | element 9 |
| 18 | -6.045 | 0.22 | air |  |
| 19 | -614.015 | 0.41 | 1.51633 / 64.2 | element 10 |
| 20 | -4.554 | 1.09 | air |  |
| 21 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000895243 | -6.8774E-03 | -5.87727E-04 | -2.90151E-05 | -5.62248E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.78 | mm | 0.0231 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.42 | mm | 0.0497 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
