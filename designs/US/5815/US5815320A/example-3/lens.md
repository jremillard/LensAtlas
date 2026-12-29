# Zoom lens, 10 elements, 39.14 to 106.8 mm, f/4.1 to 8.28

- lens: US5815320A/example-3
- source: US5815320A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 106.8
- f_number: 4.1 to 8.28
- half_field_deg: 28.95 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 39.14 to 106.8 mm at f/4.1 to 8.28, with a half field of 28.95
to 11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.1 | 28.95 | 1.47 | 3.79 | 14.45 | 7.033408 |
| 2 | 80.01 | not given | not given | 8.96 | 6.17 | 4.19 | 35.160056 |
| 3 | 106.8 | 8.28 | 11.45 | 11.98 | 6.11 | 1.2 | 52.931259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.762 | 1.2 | 1.80518 / 35.4 | element 1 |
| 2 | -68.184 | 0.15 | air |  |
| 3 | 34.373 | 2.23 | 1.713 / 53.8 | element 2 |
| 4 | -80.12 | d4 | air |  |
| 5 | -22.044 | 1.2 | 1.51633 / 64.2 | element 3 |
| 6 | -20.428 | 0.48 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.254 | 0.8 | 1.58913 / 61.2 | element 4 |
| 9 | 46.823 | 2.79 | 1.80518 / 25.4 | element 5 |
| 10 | -56.423 | 2.3 | air |  |
| 11 | 29.576 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 12.817 | 4.8 | 1.58313 / 59.4 | element 7 |
| 13 | -18.966 | d13 | air | asphere |
| 14 | -22.913 | 2.8 | 1.84666 / 23.8 | element 8 |
| 15 | -17.489 | 0.25 | air |  |
| 16 | -22.41 | 1.3 | 1.6968 / 55.5 | element 9 |
| 17 | -110.884 | 3.12 | air |  |
| 18 | -22.53 | 1.5 | 1.6968 / 55.5 | element 10 |
| 19 | -132.448 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 1.49015E-05 | 2.66283E-07 | -4.77134E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 80.01 | mm | 0.32 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 106.8 | mm | 0.427 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
