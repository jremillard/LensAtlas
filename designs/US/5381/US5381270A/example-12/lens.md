# Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47

- lens: US5381270A/example-12
- source: US5381270A
- example: Example 12, in text.md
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
- Stop: 1 behind surface 10, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 3.95 | 31 | 8.88 | 9.909181 |
| 2 | 50 | not given | not given | 5.7 | 21.31543 |
| 3 | 68 | 7.47 | 17.65 | 3.53 | 36.025117 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.152 | 2.19 | 1.51742 / 52.15 | element 1 |
| 2 | 152.379 | 1.18 | air |  |
| 3 | -16.512 | 0.8 | 1.8042 / 47.2 | element 2 |
| 4 | -89.189 | 4.34 | air |  |
| 5 | -875.652 | 2.84 | 1.54072 / 47.2 | element 3 |
| 6 | -9.941 | 0.25 | air |  |
| 7 | -9.493 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | -13.77 | 0.2 | air |  |
| 9 | 29.827 | 2.84 | 1.48749 / 70.44 | element 5 |
| 10 | -32.265 | d10 | air |  |
| 11 | -308.1 | 3.16 | 1.5927 / 35.45 | element 6 |
| 12 | -15.487 | 1.26 | air |  |
| 13 | -15.922 | 1.2 | 1.7725 / 49.62 | element 7 |
| 14 | 429.026 | 3.56 | air |  |
| 15 | -11.486 | 1.3 | 1.7725 / 49.62 | element 8 |
| 16 | -33.383 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that in all the examples it is 1.0 mm behind the forward lens group.
