# Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6

- lens: US4896950A/example-14
- source: US4896950A
- example: Example 14, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 295
- f_number: 4 to 5.6
- half_field_deg: 31 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 36 to 295 mm at f/4 to 5.6, with a
half field of 31 to 4.2 degrees. The table gives 3 positions.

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
| 1 | 36 | 4 | 31 | 3 | 33.7 | 4.6 | 30.4 | 96.799049 |
| 2 | not given | not given | not given | 37.2 | 16.6 | 22 | 15.3 | 126.940629 |
| 3 | 295 | 5.6 | 4.2 | 60 | 0.5 | 33.6 | 5.2 | 147.019669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.39 | 3.5 | 1.72047 / 34.7 | element 1 |
| 2 | 76.27 | 12.5 | 1.497 / 81.6 | element 2 |
| 3 | -273.75 | 0.1 | air |  |
| 4 | 67.21 | 7 | 1.497 / 81.6 | element 3 |
| 5 | 296 | d5 | air |  |
| 6 | 103.18 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 26.17 | 7 | air |  |
| 8 | -69.01 | 3 | 1.84666 / 23.9 | element 5 |
| 9 | -57.11 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 82.56 | 1.2 | air |  |
| 11 | 43.4 | 6.7 | 1.84666 / 23.9 | element 7 |
| 12 | -44.79 | 1.4 | air |  |
| 13 | -32.44 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 319.64 | d14 | air |  |
| 15 | infinity | 1.09 | air | stop |
| 16 | 148.74 | 4 | 1.6968 / 56.5 | element 9 |
| 17 | -149.34 | 0.1 | air |  |
| 18 | 76.08 | 4 | 1.60311 / 60.7 | element 10 |
| 19 | 208.42 | 0.1 | air |  |
| 20 | 1000 | 5 | 1.62299 / 58.2 | element 11 |
| 21 | -39.13 | 3 | 1.84666 / 23.9 | element 12 |
| 22 | -109.54 | d22 | air |  |
| 23 | -199.38 | 5 | 1.92286 / 20.9 | element 13 |
| 24 | -47.67 | 1.8 | 1.883 / 40.8 | element 14 |
| 25 | 98.86 | d25 | air |  |
| 26 | -174.67 | 9 | 1.62299 / 58.2 | element 15 |
| 27 | -31.16 | 2.5 | 1.883 / 40.8 | element 16 |
| 28 | -59.63 | 0.1 | air |  |
| 29 | 328.43 | 7 | 1.51823 / 59 | element 17 |
| 30 | -73.26 | 0.1 | air |  |
| 31 | 62.31 | 2 | 1.84666 / 23.9 | element 18 |
| 32 | 40.08 | 8 | 1.6516 / 58.6 | element 19 |
| 33 | 115.3 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 295 | mm | 1.5 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for position 2.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
