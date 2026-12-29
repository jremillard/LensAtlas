# Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3

- lens: US4854683A/example-4
- source: US4854683A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 67.9
- f_number: 3.6 to 6.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 39.1 to 67.9 mm at f/3.6 to 6.3. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | not given | 12.207 | 2.318 | 9.415605 |
| 2 | 51.6 | not given | not given | 6.236 | 18.525 | 9.423879 |
| 3 | 67.9 | 6.3 | not given | 1.703 | 39.871 | 9.438206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.227 | 2.2 | 1.8061 / 33.3 | element 1 |
| 2 | 37.667 | 0.65 | air |  |
| 3 | -61.808 | 0.8 | 1.62004 / 36.3 | element 2 |
| 4 | 12.451 | 5.36 | air |  |
| 5 | 30.319 | 0.75 | 1.80518 / 25.5 | element 3 |
| 6 | 15.406 | 3 | 1.6968 / 55.5 | element 4 |
| 7 | -25.298 | d7 | air |  |
| 8 | -49.885 | 3.9 | 1.57501 / 41.5 | element 5 |
| 9 | -16.184 | 2.27 | air |  |
| 10 | -13.88 | 1.3 | 1.713 / 53.9 | element 6 |
| 11 | 221.31 | d11 | air |  |
| 12 | -18601.43 | 4.93 | 1.744 / 44.9 | element 7 |
| 13 | -57.858 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- The change of d7 for a magnification of -1/40: 0.614, 0.466 and 0.354.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
