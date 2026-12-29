# Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9

- lens: US6888683B2/example-10
- source: US6888683B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.95 to 19.82
- f_number: 2.8 to 4.9
- half_field_deg: 33.2 to 12.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 7 elements and
4 aspheric surfaces. The focal length is 6.95 to 19.82 mm at f/2.8 to 4.9, with a half field of 33.2
to 12.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.95 | 2.8 | 33.2 | 16 | 5.41 | 1.71 | 1.458558 |
| 2 | 11.17 | not given | not given | 8.01 | 6.92 | 5.37 | 1.471028 |
| 3 | 19.82 | 4.9 | 12.95 | 1.53 | 4.53 | 15.52 | 1.49756 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.517 | 1.5 | 1.8061 / 40.7 | element 1 |
| 2 | 6.546 | 2.39 | air | asphere |
| 3 | 10.472 | 1.61 | 1.92286 / 18.9 | element 2 |
| 4 | 17.375 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 11.023 | 1.73 | 1.583126 / 59.4 | element 3, asphere |
| 7 | -19.937 | 0.23 | air | asphere |
| 8 | 5.608 | 2.45 | 1.643507 / 34.4 | element 4 |
| 9 | -17.615 | 0.91 | 1.84666 / 23.8 | element 5 |
| 10 | 4.458 | d10 | air |  |
| 11 | 18.804 | 1.49 | 1.527082 / 50.3 | element 6 |
| 12 | -96.678 | d12 | air |  |
| 13 | 17.357 | 1.66 | 1.72727 / 40.6 | element 7, asphere |
| 14 | 94.511 | 0.75 | air |  |
| 15 | infinity | 3.42 | 1.51633 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.29038E-04 | -7.36924E-06 | 2.34103E-07 | -8.93361E-09 |
| 6 | 0 | 6.05876E-05 | 1.21497E-05 | -6.68719E-08 | 0 |
| 7 | 0 | 1.59111E-04 | 1.1364E-05 | 0 | 0 |
| 13 | 0 | -2.72178E-04 | 1.70604E-05 | -8.01931E-07 | 1.40239E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.95 | mm | 0.0278 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 11.17 | mm | 0.0447 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 19.82 | mm | 0.0793 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
