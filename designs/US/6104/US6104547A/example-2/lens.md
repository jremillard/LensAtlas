# Zoom lens, 11 elements, 1 to 3 mm, f/2.5 to 2.76

- lens: US6104547A/example-2
- source: US6104547A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.5 to 2.76
- half_field_deg: 32.6 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 1 to 3 mm at f/2.5 to
2.76, with a half field of 32.6 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 32.6 | 0.12 | 2.54 | 0.91 | 0.2 | 0.814084 |
| 2 | 1.59 | not given | not given | 1.15 | 1.51 | 0.69 | 0.41 | 0.818851 |
| 3 | 3 | 2.76 | 12.05 | 2.26 | 0.4 | 0.4 | 0.71 | 0.810108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.318 | 0.2 | 1.761821 / 26.5 | element 1 |
| 2 | 4.094 | 0.12 | air |  |
| 3 | 5.177 | 0.46 | 1.696797 / 55.5 | element 2 |
| 4 | 129.124 | 0.04 | air |  |
| 5 | 3.922 | 0.5 | 1.882997 / 40.8 | element 3 |
| 6 | 28.3 | d6 | air |  |
| 7 | 4.707 | 0.14 | 1.834807 / 42.7 | element 4 |
| 8 | 0.992 | 0.42 | air |  |
| 9 | -5.057 | 0.14 | 1.603112 / 60.7 | element 5 |
| 10 | 2.278 | 0.04 | air |  |
| 11 | 1.676 | 0.36 | 1.846659 / 23.8 | element 6 |
| 12 | 6.625 | d12 | air |  |
| 13 | infinity | 0.24 | air | stop |
| 14 | 26.002 | 0.24 | 1.834807 / 42.7 | element 7 |
| 15 | -5.311 | d15 | air |  |
| 16 | 1.58 | 0.42 | 1.772499 / 49.6 | element 8 |
| 17 | -19.908 | 0.12 | air |  |
| 18 | -4.156 | 0.4 | 1.846659 / 23.8 | element 9 |
| 19 | 1.549 | 0.2 | air |  |
| 20 | 117.585 | 0.36 | 1.696797 / 55.5 | element 10 |
| 21 | -2.569 | 0.04 | air |  |
| 22 | 2.658 | 0.4 | 1.603112 / 60.7 | element 11 |
| 23 | -8.135 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.59 | mm | 0.00636 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
