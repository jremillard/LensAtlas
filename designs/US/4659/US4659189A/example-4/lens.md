# Zoom lens, 15 elements, 101.47 to 293.81 mm, f/5.6

- lens: US4659189A/example-4
- source: US4659189A
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101.47 to 293.81
- f_number: 5.6
- half_field_deg: 12.05 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of reduced total length". It has 15
elements with spherical surfaces only. The focal length is 101.47 to 293.81 mm at f/5.6, with a half
field of 12.05 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 101.47 | 5.6 | 12.05 | 3.6893 | 36.2034 | 12.1346 | 84.75525 |
| 2 | 173.4 | not given | not given | 37.1073 | 23.5608 | 4.9682 | 87.858677 |
| 3 | 293.81 | not given | 4.2 | 57.5893 | 3.6916 | 12.6964 | 89.759164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.204 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 86.643 | 0.11 | air |  |
| 3 | 86.669 | 7.4 | 1.48749 / 70.1 | element 2 |
| 4 | -974.788 | 0.2 | air |  |
| 5 | 106.094 | 5 | 1.48749 / 70.1 | element 3 |
| 6 | -1276.995 | d6 | air |  |
| 7 | -264.62 | 1.5 | 1.6968 / 55.5 | element 4 |
| 8 | 54.277 | 4.41 | air |  |
| 9 | -54.962 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 54.848 | 3.6 | 1.84666 / 23.9 | element 6 |
| 11 | -2218.045 | d11 | air |  |
| 12 | 108.21 | 7.13 | 1.52301 / 50.8 | element 7 |
| 13 | -31.252 | 2.4 | 1.80518 / 25.4 | element 8 |
| 14 | -56.89 | d14 | air |  |
| 15 | 24.943 | 8.5 | 1.60311 / 60.7 | element 9 |
| 16 | -258.779 | 1.5 | 1.7725 / 49.6 | element 10 |
| 17 | 88.017 | 1.2 | air |  |
| 18 | 39.231 | 2.1 | 1.834 / 37.2 | element 11 |
| 19 | 15.533 | 6.8 | 1.6172 / 54 | element 12 |
| 20 | 42.791 | 5.87 | air |  |
| 21 | 160.177 | 3.5 | 1.59551 / 39.2 | element 13 |
| 22 | -41.022 | 3.13 | air |  |
| 23 | -23.061 | 1 | 1.816 / 46.6 | element 14 |
| 24 | 24.016 | 5 | 1.5927 / 35.3 | element 15 |
| 25 | -59.675 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101.47 | mm | 0.406 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 173.4 | mm | 0.694 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 293.81 | mm | 1.18 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
