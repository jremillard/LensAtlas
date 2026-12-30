# Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47

- lens: US5381270A/example-1
- source: US5381270A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.95 to 7.47
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.95 to 7.47, with a
half field of 31 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.95 | 31 | 9.1 | 10.501717 |
| 2 | 50 | not given | not given | 5.86 | 22.316759 |
| 3 | 68 | 7.47 | 17.65 | 3.66 | 37.471656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.733 | 2.06 | 1.67003 / 47.2 | element 1 |
| 2 | 29.018 | 1.27 | air |  |
| 3 | -16.944 | 1.36 | 1.7725 / 49.62 | element 2 |
| 4 | -437.49 | 2.49 | air |  |
| 5 | 132.626 | 0.8 | 1.834 / 37.34 | element 3 |
| 6 | 11.215 | 3.1 | 1.56883 / 56.04 | element 4 |
| 7 | -22.798 | 0.2 | air |  |
| 8 | 20.731 | 2.76 | 1.5168 / 64.2 | element 5 |
| 9 | -18.712 | d9 | air |  |
| 10 | -119.824 | 3.35 | 1.5927 / 35.45 | element 6 |
| 11 | -13.789 | 1.07 | air |  |
| 12 | -14.292 | 1.2 | 1.7725 / 49.62 | element 7 |
| 13 | -126.414 | 3.23 | air |  |
| 14 | -11.573 | 1.3 | 1.7725 / 49.62 | element 8 |
| 15 | -37.963 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that in all the examples it is 1.0 mm behind the forward lens group.
