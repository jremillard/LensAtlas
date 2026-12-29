# Zoom lens, 14 elements, 1 to 19.87 mm, f/1.65 to 3.69

- lens: US5847882A/example-10
- source: US5847882A
- example: Example 10, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.87
- f_number: 1.65 to 3.69
- half_field_deg: 31.05 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 19.87 mm at f/1.65 to 3.69, with a half field
of 31.05 to 1.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.05 | 0.22 | 6.68 | 0.58 | 2.45 | 1.046483 |
| 2 | 7.91 | not given | not given | 5.2 | 1.7 | 2.08 | 0.95 | 1.038084 |
| 3 | 19.87 | 3.69 | 1.75 | 6.61 | 0.29 | 0.61 | 2.42 | 1.039721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.732 | 0.29 | 1.846659 / 23.8 | element 1 |
| 2 | 7.953 | 0.05 | air |  |
| 3 | 8.799 | 0.86 | 1.603112 / 60.7 | element 2 |
| 4 | -32.308 | 0.04 | air |  |
| 5 | 5.653 | 0.76 | 1.603112 / 60.7 | element 3 |
| 6 | 19.248 | d6 | air |  |
| 7 | 9.166 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.503 | 0.53 | air |  |
| 9 | -2.044 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 5.523 | 0.21 | air |  |
| 11 | 5.616 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -5.616 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 73.706 | 0.61 | 1.719995 / 50.3 | element 7 |
| 15 | -4.809 | 0.05 | air |  |
| 16 | 5.495 | 1.23 | 1.719995 / 50.3 | element 8 |
| 17 | -2.423 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -8.359 | d18 | air |  |
| 19 | -3.083 | 0.49 | 1.846659 / 23.8 | element 10 |
| 20 | -1.899 | 0.17 | 1.603112 / 60.7 | element 11 |
| 21 | 3.989 | d21 | air |  |
| 22 | 9.068 | 0.69 | 1.51633 / 64.2 | element 12 |
| 23 | -3.667 | 0.05 | air |  |
| 24 | 3.03 | 0.15 | 1.846659 / 23.8 | element 13 |
| 25 | 1.459 | 1.13 | 1.517417 / 52.4 | element 14 |
| 26 | -12.233 | 0.49 | air |  |
| 27 | infinity | 0.91 | 1.51633 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 7.91 | mm | 0.0316 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 19.87 | mm | 0.0795 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
