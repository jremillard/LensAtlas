# Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3

- lens: US4854683A/example-3
- source: US4854683A
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 67.9
- f_number: 3.6 to 6.3
- half_field_deg: 29.05 to 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 39.1 to 67.9 mm at f/3.6 to 6.3, with a half field of 29.05 to
18.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | 29.05 | 11.42 | 1.662 | 9.740968 |
| 2 | 51.6 | not given | not given | 5.603 | 17.742 | 9.750906 |
| 3 | 67.9 | 6.3 | 18.1 | 1.187 | 38.922 | 9.766742 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.462 | 2.4 | 1.8503 / 32.2 | element 1 |
| 2 | 42.819 | 0.46 | air |  |
| 3 | -93.455 | 0.8 | 1.68893 / 31.2 | element 2 |
| 4 | 11.13 | 5.27 | air |  |
| 5 | 25.614 | 0.75 | 1.80518 / 25.5 | element 3 |
| 6 | 17.586 | 2.8 | 1.58913 / 61.3 | element 4 |
| 7 | -21.238 | d7 | air |  |
| 8 | -35.618 | 3.6 | 1.53172 / 48.8 | element 5 |
| 9 | -14.709 | 2.38 | air |  |
| 10 | -12.765 | 1.3 | 1.62041 / 60.3 | element 6 |
| 11 | 185.129 | d11 | air |  |
| 12 | -730.371 | 5.1 | 1.72 / 50.3 | element 7 |
| 13 | -53.028 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
