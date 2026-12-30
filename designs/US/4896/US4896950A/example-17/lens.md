# Zoom lens, 19 elements, 39.2 to 291.8 mm, f/4 to 5.6

- lens: US4896950A/example-17
- source: US4896950A
- example: Example 17, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 291.8
- f_number: 4 to 5.6
- half_field_deg: 28.9 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 39.2 to 291.8 mm at f/4 to 5.6,
with a half field of 28.9 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.2 | 4 | 28.9 | 5.7 | 30.97 | 6.78 | 28.76 | 98.933895 |
| 2 | not given | not given | not given | 37.05 | 15.98 | 22.72 | 14.86 | 126.490576 |
| 3 | 291.8 | 5.6 | 4.25 | 59.68 | 0.08 | 34.23 | 4.83 | 146.392329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.82 | 3.5 | 1.72047 / 34.7 | element 1 |
| 2 | 76.48 | 12.5 | 1.497 / 81.6 | element 2 |
| 3 | -268.11 | 0.1 | air |  |
| 4 | 65.02 | 7 | 1.497 / 81.6 | element 3 |
| 5 | 233.44 | d5 | air |  |
| 6 | 98 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 25.6 | 7 | air |  |
| 8 | -65.55 | 3 | 1.84666 / 23.9 | element 5 |
| 9 | -57.44 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 80.59 | 1.2 | air |  |
| 11 | 44.7 | 6.7 | 1.84666 / 23.9 | element 7 |
| 12 | -42.89 | 1.4 | air |  |
| 13 | -31.86 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 563.26 | d14 | air |  |
| 15 | infinity | 0.08 | air | stop |
| 16 | 97.14 | 4 | 1.697 / 48.5 | element 9 |
| 17 | 4286.86 | 0.1 | air |  |
| 18 | 198.44 | 4 | 1.6516 / 58.6 | element 10 |
| 19 | -17285.65 | 0.1 | air |  |
| 20 | 192.56 | 7 | 1.60729 / 59.4 | element 11 |
| 21 | -32.4 | 2 | 1.80518 / 25.4 | element 12 |
| 22 | -80.87 | d22 | air |  |
| 23 | -169.9 | 5 | 1.92286 / 20.9 | element 13 |
| 24 | -55.82 | 1.8 | 1.883 / 40.8 | element 14 |
| 25 | 110.41 | d25 | air |  |
| 26 | -227.44 | 9 | 1.62299 / 58.2 | element 15 |
| 27 | -32.86 | 2.1 | 1.883 / 40.8 | element 16 |
| 28 | -63.32 | 0.1 | air |  |
| 29 | 268.52 | 7 | 1.51823 / 59 | element 17 |
| 30 | -80.88 | 0.1 | air |  |
| 31 | 74.74 | 2 | 1.80518 / 25.4 | element 18 |
| 32 | 46.72 | 8.5 | 1.60311 / 60.7 | element 19 |
| 33 | 214.01 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 291.8 | mm | 1.5 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for position 2.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
