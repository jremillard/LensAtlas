# Zoom lens, 8 elements, 6.76 to 19.09 mm, f/2.88 to 5

- lens: US6888683B2/example-6
- source: US6888683B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.76 to 19.09
- f_number: 2.88 to 5
- half_field_deg: 33.95 to 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 8 elements and
2 aspheric surfaces. The focal length is 6.76 to 19.09 mm at f/2.88 to 5, with a half field of 33.95
to 13.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.76 | 2.88 | 33.95 | 18.47 | 3.57 | 2.08 | 3.049742 |
| 2 | 13 | not given | not given | 6.45 | 3.25 | 9.63 | 3.052412 |
| 3 | 19.09 | 5 | 13.4 | 2.34 | 3.29 | 16.82 | 3.06535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.018 | 1.5 | 1.80238 / 40.8 | element 1 |
| 2 | 5.744 | 1.97 | air | asphere |
| 3 | 10.228 | 2.7 | 1.846659 / 23.8 | element 2 |
| 4 | 33.176 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 15.337 | 1.3 | 1.696797 / 55.5 | element 3 |
| 7 | -78.663 | 0.2 | air |  |
| 8 | 6.997 | 2.86 | 1.7433 / 49.2 | element 4, asphere |
| 9 | -13.532 | 0.7 | 1.749497 / 35.3 | element 5 |
| 10 | 5.016 | d10 | air |  |
| 11 | 18.343 | 0.6 | 1.846659 / 23.8 | element 6 |
| 12 | 9.017 | 2 | 1.563839 / 60.7 | element 7 |
| 13 | -47.741 | d13 | air |  |
| 14 | 21 | 1.65 | 1.6727 / 32.1 | element 8 |
| 15 | -135.884 | 1.5 | air |  |
| 16 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.50011 | 5.34016E-04 | -7.35171E-07 | -3.40652E-09 | -1.3786E-10 |
| 8 | -0.304524 | 4.53886E-05 | 1.51254E-06 | -2.49007E-08 | -5.02936E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.76 | mm | 0.027 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 19.09 | mm | 0.0764 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
