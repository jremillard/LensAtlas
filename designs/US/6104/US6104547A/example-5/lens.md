# Zoom lens, 11 elements, 1 to 3 mm, f/2.5 to 2.54

- lens: US6104547A/example-5
- source: US6104547A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 2.54
- half_field_deg: 31.1 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 1 to 3 mm at f/2.5 to
2.54, with a half field of 31.1 to 11.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 31.1 | 0.19 | 2.73 | 1.01 | 0.19 | 0.604807 |
| 2 | 1.6 | not given | not given | 1.32 | 1.6 | 0.89 | 0.3 | 0.607838 |
| 3 | 3 | 2.54 | 11.4 | 2.55 | 0.38 | 0.81 | 0.38 | 0.606459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.671 | 0.25 | 1.846659 / 23.8 | element 1 |
| 2 | 6.21 | 0.79 | 1.67 / 57.3 | element 2 |
| 3 | -45.835 | 0.04 | air |  |
| 4 | 4.315 | 0.49 | 1.740999 / 52.6 | element 3 |
| 5 | 10.011 | d5 | air |  |
| 6 | 13.857 | 0.15 | 1.7865 / 50 | element 4 |
| 7 | 1.574 | 0.48 | air |  |
| 8 | -23.814 | 0.13 | 1.725999 / 53.6 | element 5 |
| 9 | 1.875 | 0.21 | air |  |
| 10 | 2.103 | 0.4 | 1.846659 / 23.8 | element 6 |
| 11 | 6.902 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 13.555 | 0.19 | 1.799516 / 42.2 | element 7 |
| 14 | -5.441 | d14 | air |  |
| 15 | 1.623 | 0.47 | 1.800999 / 35 | element 8 |
| 16 | -1.349 | 0.14 | 1.846659 / 23.8 | element 9 |
| 17 | 1.433 | 0.4 | air |  |
| 18 | 9.869 | 0.3 | 1.754998 / 52.3 | element 10 |
| 19 | -4.317 | 0.04 | air |  |
| 20 | 2.344 | 0.38 | 1.785896 / 44.2 | element 11 |
| 21 | 24.552 | d21 | air |  |
| 22 | infinity | 0.94 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
