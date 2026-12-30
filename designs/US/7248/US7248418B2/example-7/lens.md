# Zoom lens, 7 elements, 5.91 to 11.83 mm, f/2.57 to 5

- lens: US7248418B2/example-7
- source: US7248418B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 11.83
- f_number: 2.57 to 5
- half_field_deg: 26.9 to 14.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 5.91 to 11.83 mm
at f/2.57 to 5, with a half field of 26.9 to 14.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.91 | 2.57 | 26.9 | 6.4 | 3.73 | 0.8 | 0.599264 |
| 2 | 8.28 | not given | not given | 4.51 | 1.96 | 4.47 | 0.583101 |
| 3 | 11.83 | 5 | 14.25 | 0.5 | 0.64 | 9.8 | 0.602495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.692 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 5.961 | 2.5 | air |  |
| 3 | infinity | 7.5 | 1.49171 / 57.4 |  |
| 4 | infinity | 1 | 1.49171 / 57.4 | element 2 |
| 5 | -11.8 | d5 | air | asphere |
| 6 | infinity | 0.7 | air | stop |
| 7 | 4.465 | 1.7 | 1.51633 / 64.1 | element 3 |
| 8 | 6.154 | 0.15 | air |  |
| 9 | 21.445 | 1.7 | 1.719995 / 50.2 | element 4 |
| 10 | 11.791 | 0.6 | 1.84666 / 23.8 | element 5 |
| 11 | 6.475 | 0.4 | air |  |
| 12 | 5.672 | 1.7 | 1.583126 / 59.4 | element 6, asphere |
| 13 | -5.766 | d13 | air | asphere |
| 14 | 53.004 | 0.8 | 1.806098 / 40.9 | element 7 |
| 15 | 5.515 | d15 | air | asphere |
| 16 | infinity | 0.6 | 1.806098 / 40.9 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.53416 | -6.35417E-05 | 5.63914E-08 | 3.57834E-07 | -3.1739E-08 |
| 12 | -3.3713 | -1.45081E-03 | -6.48134E-04 | 5.78733E-05 | -2.293E-05 |
| 13 | 1.75909 | 1.2936E-03 | -5.63191E-04 | 4.14608E-05 | -1.20433E-05 |
| 15 | 2.69325 | -2.4933E-03 | -2.68396E-04 | 7.85789E-05 | -1.02456E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 8.28 | mm | 0.0331 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 11.83 | mm | 0.0473 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
