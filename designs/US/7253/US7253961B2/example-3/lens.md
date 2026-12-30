# Zoom lens, 12 elements, 3.6 to 71.2 mm, f/1.85 to 3.5

- lens: US7253961B2/example-3
- source: US7253961B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 71.2
- f_number: 1.85 to 3.5
- half_field_deg: 14.95 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and one aspheric surface. The focal length is 3.6 to 71.2 mm
at f/1.85 to 3.5, with a half field of 14.95 to 0.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.85 | 14.95 | 0.38 | 17.79 | 1.89 | 8.86 | 4.11 |
| 2 | 6.88 | not given | not given | 5.6 | 8.63 | 3.22 | 5.18 | 7.79 |
| 3 | 71.2 | 3.5 | 0.8 | 17.89 | 1 | 1.26 | 11.82 | 1.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.643 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.293 | 4.25 | 1.696797 / 55.5 | element 2 |
| 3 | -282.663 | 0.2 | air |  |
| 4 | 18.571 | 2.64 | 1.804 / 46.6 | element 3 |
| 5 | 41.963 | d5 | air |  |
| 6 | 27.302 | 0.6 | 1.882997 / 40.8 | element 4 |
| 7 | 4.164 | 2.45 | air |  |
| 8 | -16.016 | 0.6 | 1.882997 / 40.8 | element 5 |
| 9 | 19.33 | 0.5 | air |  |
| 10 | 9.019 | 1.64 | 1.92286 / 18.9 | element 6 |
| 11 | 95.084 | 0.57 | air |  |
| 12 | 14.985 | 0.6 | 1.834 / 37.2 | element 7 |
| 13 | 10.483 | d13 | air |  |
| 14 | 17.404 | 2.24 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -23.178 | d15 | air |  |
| 16 | infinity | 2.13 | air | stop |
| 17 | -891.975 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 14.695 | 2.18 | 1.517417 / 52.4 | element 10 |
| 19 | -15.927 | d19 | air |  |
| 20 | 14.659 | 2.63 | 1.622992 / 58.2 | element 11 |
| 21 | -7.342 | 0.6 | 1.8061 / 33.3 | element 12 |
| 22 | -17.649 | d22 | air |  |
| 23 | infinity | 0.3 | 1.544 / 70 |  |
| 24 | infinity | 1.2 | 1.514 / 60 |  |
| 25 | infinity | 0.42 | 1.544 / 70 |  |
| 26 | infinity | 0.7 | air |  |
| 27 | infinity | 0.7 | 1.5 / 60 |  |
| 28 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 1.78298 | -2.00006E-04 | 6.16221E-06 | -8.4848E-07 | 4.96148E-08 | -1.03752E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.88 | mm | 0.0275 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 71.2 | mm | 0.285 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
