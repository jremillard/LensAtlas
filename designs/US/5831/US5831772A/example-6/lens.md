# Zoom lens, 8 elements, 39.14 to 105.02 mm, f/4.1 to 8.3

- lens: US5831772A/example-6
- source: US5831772A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 105.02
- f_number: 4.1 to 8.3
- half_field_deg: 28.9 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and one
aspheric surface. The focal length is 39.14 to 105.02 mm at f/4.1 to 8.3, with a half field of 28.9
to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.1 | 28.9 | 3.26 | 19.39 | 7.595069 |
| 2 | 65.67 | not given | not given | 12.73 | 8.35 | 30.115502 |
| 3 | 105.02 | 8.3 | 11.65 | 17.82 | 1.09 | 63.676095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.94 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -630.47 | 0.15 | air |  |
| 3 | 26.37 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | -129.17 | d4 | air |  |
| 5 | infinity | 1.4 | air | stop |
| 6 | -18.04 | 0.7 | 1.48749 / 70.2 | element 3 |
| 7 | 19.12 | 1 | air |  |
| 8 | 18.05 | 1.7 | 1.80518 / 25.4 | element 4 |
| 9 | 67.41 | 3.35 | air |  |
| 10 | 24.37 | 1 | 1.84666 / 23.8 | element 5 |
| 11 | 10.88 | 4.7 | 1.58313 / 59.4 | element 6 |
| 12 | -21.46 | d12 | air | asphere |
| 13 | -22.5 | 3.2 | 1.84666 / 23.8 | element 7 |
| 14 | -16.87 | 0.83 | air |  |
| 15 | -17.99 | 1.3 | 1.713 / 53.8 | element 8 |
| 16 | 258.8 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 3.05E-05 | -4.33E-08 | 1.09E-13 | -7.96E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 65.67 | mm | 0.263 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 105.02 | mm | 0.42 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
