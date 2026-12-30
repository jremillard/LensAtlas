# Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8

- lens: US4781447A/example-11
- source: US4781447A
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 73.7
- f_number: 3.6 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Ultra compact zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 39.1 to 73.7 mm at f/3.6 to 6.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | not given | 11.539 | 1.763 | 7.561993 |
| 2 | 53.7 | not given | not given | 5.795 | 19.272 | 7.556743 |
| 3 | 73.7 | 6.8 | not given | 1.608 | 43.302 | 7.556097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.382 | 2.03 | 1.8061 / 40.7 | element 1 |
| 2 | 41.925 | 0.6 | air |  |
| 3 | -54.444 | 0.8 | 1.58144 / 40.9 | element 2 |
| 4 | 12.619 | 5.31 | air |  |
| 5 | 42.655 | 2.61 | 1.7725 / 49.6 | element 3 |
| 6 | -14.377 | 0.75 | 1.84666 / 23.8 | element 4 |
| 7 | -25.981 | d7 | air |  |
| 8 | -46.768 | 3.1 | 1.72825 / 28.3 | element 5 |
| 9 | -17.868 | 2.355 | air |  |
| 10 | -14.581 | 1.33 | 1.8061 / 40.7 | element 6 |
| 11 | 172.015 | d11 | air |  |
| 12 | 167.694 | 8.05 | 1.491 / 61.4 | element 7 |
| 13 | -48.93 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 53.7 | mm | 0.215 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 73.7 | mm | 0.295 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints an image height of 21.6 mm and no angle.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
