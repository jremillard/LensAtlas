# Zoom lens, 12 elements, 1 to 3 mm, f/2.5 to 2.6

- lens: US6104547A/example-6
- source: US6104547A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 2.6
- half_field_deg: 31.1 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements with spherical surfaces only. The focal length is 1 to 3 mm at f/2.5 to
2.6, with a half field of 31.1 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 31.1 | 0.19 | 2.75 | 0.72 | 0.19 | 0.825702 |
| 2 | 1.59 | not given | not given | 1.24 | 1.7 | 0.55 | 0.36 | 0.82251 |
| 3 | 3 | 2.6 | 11.4 | 2.39 | 0.55 | 0.37 | 0.54 | 0.822671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.421 | 0.25 | 1.84666 / 23.8 | element 1 |
| 2 | 5.249 | 0.79 | 1.603112 / 60.7 | element 2 |
| 3 | -66.858 | 0.04 | air |  |
| 4 | 3.791 | 0.49 | 1.696797 / 55.5 | element 3 |
| 5 | 7.96 | d5 | air |  |
| 6 | 8.499 | 0.15 | 1.804 / 46.6 | element 4 |
| 7 | 1.32 | 0.48 | air |  |
| 8 | -31.166 | 0.13 | 1.772499 / 49.6 | element 5 |
| 9 | 1.658 | 0.21 | air |  |
| 10 | 1.855 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 6.458 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 6.286 | 0.19 | 1.743997 / 44.8 | element 7 |
| 14 | -6.357 | d14 | air |  |
| 15 | 1.488 | 0.47 | 1.804 / 46.6 | element 8 |
| 16 | 5.276 | 0.07 | air |  |
| 17 | -4.519 | 0.14 | 1.84666 / 23.8 | element 9 |
| 18 | 1.626 | 0.34 | air |  |
| 19 | -11.508 | 0.3 | 1.719995 / 50.3 | element 10 |
| 20 | -2.06 | 0.04 | air |  |
| 21 | 3.171 | 0.45 | 1.725999 / 53.6 | element 11 |
| 22 | -2.801 | 0.13 | 1.761821 / 26.5 | element 12 |
| 23 | -6.405 | d23 | air |  |
| 24 | infinity | 0.94 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 1.59 | mm | 0.00636 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
