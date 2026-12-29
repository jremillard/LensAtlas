# Zoom lens, 11 elements, 1 to 3.67 mm, f/2.5 to 2.93

- lens: US6104547A/example-4
- source: US6104547A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.67
- f_number: 2.5 to 2.93
- half_field_deg: 31.15 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 1 to 3.67 mm at f/2.5 to
2.93, with a half field of 31.15 to 9.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 31.15 | 0.19 | 3.08 | 0.65 | 0.33 | 0.618048 |
| 2 | 1.72 | not given | not given | 1.39 | 1.87 | 0.45 | 0.53 | 0.617832 |
| 3 | 3.67 | 2.93 | 9.35 | 2.7 | 0.57 | 0.2 | 0.78 | 0.612424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.314 | 0.25 | 1.846659 / 23.8 | element 1 |
| 2 | 4.736 | 0.79 | 1.58913 / 61.2 | element 2 |
| 3 | -79.186 | 0.04 | air |  |
| 4 | 3.834 | 0.49 | 1.794997 / 45.3 | element 3 |
| 5 | 7.095 | d5 | air |  |
| 6 | 9.177 | 0.15 | 1.834807 / 42.7 | element 4 |
| 7 | 1.266 | 0.48 | air |  |
| 8 | -28.327 | 0.13 | 1.788001 / 47.4 | element 5 |
| 9 | 1.918 | 0.21 | air |  |
| 10 | 2.054 | 0.4 | 1.846659 / 23.8 | element 6 |
| 11 | 11.141 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | infinity | 0.19 | 1.743198 / 49.3 | element 7 |
| 14 | -7.397 | d14 | air |  |
| 15 | 2.635 | 0.38 | 1.725999 / 53.6 | element 8 |
| 16 | -80.984 | 0.04 | air |  |
| 17 | 1.536 | 0.3 | 1.6968 / 56.5 | element 9 |
| 18 | 8.646 | 0.15 | air |  |
| 19 | -10.837 | 0.34 | 1.846659 / 23.8 | element 10 |
| 20 | 1.186 | 0.19 | air |  |
| 21 | 4.069 | 0.38 | 1.772499 / 49.6 | element 11 |
| 22 | -2.73 | d22 | air |  |
| 23 | infinity | 0.94 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.72 | mm | 0.00688 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 3.67 | mm | 0.0147 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
