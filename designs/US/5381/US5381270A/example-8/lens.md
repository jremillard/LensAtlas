# Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47

- lens: US5381270A/example-8
- source: US5381270A
- example: Example 8, in text.md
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
| 1 | 36 | 3.95 | 31 | 9.44 | 10.518502 |
| 2 | 50 | not given | not given | 6.45 | 22.402249 |
| 3 | 68 | 7.47 | 17.65 | 4.42 | 37.645979 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.046 | 2.11 | 1.56732 / 42.84 | element 1 |
| 2 | 58.928 | 1.13 | air |  |
| 3 | -15.24 | 0.8 | 1.7725 / 49.62 | element 2 |
| 4 | 193.565 | 2.09 | air |  |
| 5 | 394.532 | 0.8 | 1.834 / 37.34 | element 3 |
| 6 | 12.623 | 3.23 | 1.56883 / 56.04 | element 4 |
| 7 | -16.964 | 0.2 | air |  |
| 8 | 20.424 | 2.84 | 1.48749 / 70.44 | element 5 |
| 9 | -17.589 | d9 | air |  |
| 10 | -22.596 | 2.2 | 1.76182 / 26.55 | element 6 |
| 11 | -15.112 | 2.1 | air |  |
| 12 | -20.065 | 1.2 | 1.7725 / 49.62 | element 7 |
| 13 | -73.013 | 3.35 | air |  |
| 14 | -10.746 | 1.3 | 1.7725 / 49.62 | element 8 |
| 15 | -29.724 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 5 is printed as 1.884 and taken as 1.834. As printed, the
  focal length does not follow from the table. A program tried every single wrong digit, lost sign
  and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Stop: the text says that in all the examples it is 1.0 mm behind the forward lens group.
