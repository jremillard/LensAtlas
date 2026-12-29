# Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3

- lens: US4854683A/example-6
- source: US4854683A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 67.9
- f_number: 3.6 to 6.3
- half_field_deg: 29.2 to 17.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 39.1 to 67.9 mm at f/3.6 to 6.3, with a half field of 29.2 to
17.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | 29.2 | 10.904 | 1.949 | 9.723062 |
| 2 | 51.6 | not given | not given | 5.091 | 18.038 | 9.711449 |
| 3 | 67.9 | 6.3 | 17.95 | 0.678 | 39.23 | 9.687687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.383 | 2.6 | 1.8061 / 33.3 | element 1 |
| 2 | 63.955 | 0.62 | air |  |
| 3 | -59.202 | 0.8 | 1.71736 / 29.5 | element 2 |
| 4 | 11.532 | 3.35 | air |  |
| 5 | -28.176 | 2 | 1.497 / 81.6 | element 3 |
| 6 | -22.943 | 0.15 | air |  |
| 7 | 25.971 | 2.65 | 1.497 / 81.6 | element 4 |
| 8 | -20.95 | d8 | air |  |
| 9 | -28.283 | 3.1 | 1.53172 / 48.8 | element 5 |
| 10 | -14.514 | 2.81 | air |  |
| 11 | -12.657 | 1.45 | 1.62041 / 60.3 | element 6 |
| 12 | -1442.38 | d12 | air |  |
| 13 | -738.79 | 4.5 | 1.6968 / 55.5 | element 7 |
| 14 | -60.904 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
