# Zoom lens, 11 elements, 1 to 2.53 mm, f/2.5 to 2.73

- lens: US6104547A/example-3
- source: US6104547A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.53
- f_number: 2.5 to 2.73
- half_field_deg: 29.9 to 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 1 to 2.53 mm at f/2.5 to
2.73, with a half field of 29.9 to 12.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 29.9 | 0.11 | 1.96 | 0.59 | 0.18 | 0.733705 |
| 2 | 1.5 | not given | not given | 0.76 | 1.3 | 0.44 | 0.33 | 0.733394 |
| 3 | 2.53 | 2.73 | 12.8 | 1.47 | 0.6 | 0.29 | 0.48 | 0.733339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.838 | 0.25 | 1.846659 / 23.8 | element 1 |
| 2 | 4.823 | 0.67 | 1.62041 / 60.3 | element 2 |
| 3 | -23.308 | 0.04 | air |  |
| 4 | 2.924 | 0.5 | 1.772499 / 49.6 | element 3 |
| 5 | 7.275 | d5 | air |  |
| 6 | 5.758 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.055 | 0.61 | air |  |
| 8 | -1.852 | 0.13 | 1.772499 / 49.6 | element 5 |
| 9 | 2.183 | 0.4 | 1.846659 / 23.8 | element 6 |
| 10 | -4.664 | d10 | air |  |
| 11 | infinity | 0.36 | air | stop |
| 12 | 5.225 | 0.22 | 1.639999 / 60.1 | element 7 |
| 13 | -5.73 | d13 | air |  |
| 14 | 1.504 | 0.43 | 1.772499 / 49.6 | element 8 |
| 15 | -12.639 | 0.09 | air |  |
| 16 | -4.382 | 0.36 | 1.805181 / 25.4 | element 9 |
| 17 | 1.305 | 0.14 | air |  |
| 18 | 10.118 | 0.36 | 1.696797 / 55.5 | element 10 |
| 19 | -2.767 | 0.04 | air |  |
| 20 | 2.257 | 0.32 | 1.563839 / 60.7 | element 11 |
| 21 | -36.635 | d21 | air |  |
| 22 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.53 | mm | 0.0101 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
