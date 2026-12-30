# Zoom lens, 17 elements, 36 to 131 mm, f/4.1

- lens: US4749265A/example-3
- source: US4749265A
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.1
- half_field_deg: 31 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 to 131 mm at f/4.1, with a half field of 31 to 9.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d26 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 31 | 1.83 | 27.14 | 1.76 | 2.5 | 48.589188 |
| 2 | 70.02 | 4.1 | not given | 16.13 | 12.84 | 10 | 8.55 | 48.596117 |
| 3 | 131 | 4.1 | 9.4 | 28.2 | 0.77 | 14.19 | 16.44 | 48.585751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.348 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 59.235 | 8.6 | 1.60311 / 60.7 | element 2 |
| 3 | -708.983 | 0.12 | air |  |
| 4 | 57.659 | 5.7 | 1.6968 / 55.5 | element 3 |
| 5 | 265.892 | d5 | air |  |
| 6 | 323.585 | 1.5 | 1.883 / 40.8 | element 4 |
| 7 | 22.256 | 4.88 | air |  |
| 8 | -70.172 | 1.2 | 1.804 / 46.6 | element 5 |
| 9 | 54.05 | 3.04 | air |  |
| 10 | 41.696 | 5 | 1.80518 / 25.4 | element 6 |
| 11 | -41.442 | 0.87 | air |  |
| 12 | -34.082 | 1.2 | 1.79952 / 42.2 | element 7 |
| 13 | -721.294 | d13 | air |  |
| 14 | 99.974 | 3.5 | 1.67003 / 47.3 | element 8 |
| 15 | -80.231 | 1.2 | 1.804 / 46.6 | element 9 |
| 16 | -187.247 | 1.5 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 62.327 | 2.5 | 1.713 / 53.8 | element 10 |
| 19 | 117.949 | 0.12 | air |  |
| 20 | 31.707 | 3.3 | 1.62004 / 36.3 | element 11 |
| 21 | 74.67 | 0.12 | air |  |
| 22 | 25.329 | 6.8 | 1.51742 / 52.4 | element 12 |
| 23 | -197.354 | 5.5 | 1.84666 / 23.9 | element 13 |
| 24 | 18.719 | 5.12 | air |  |
| 25 | 65.205 | 3.4 | 1.66672 / 48.3 | element 14 |
| 26 | -48.987 | d26 | air |  |
| 27 | -32.563 | 1.2 | 1.7725 / 49.6 | element 15 |
| 28 | 3199.093 | 3.1 | 1.57957 / 53.7 | element 16 |
| 29 | -37.012 | d29 | air |  |
| 30 | -71.021 | 2.8 | 1.58913 / 61 | element 17 |
| 31 | -41.935 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70.02 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
