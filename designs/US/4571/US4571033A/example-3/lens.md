# Zoom lens, 16 elements, 36 to 131.06 mm, f/4

- lens: US4571033A/example-3
- source: US4571033A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131.06
- f_number: 4
- half_field_deg: 31 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 36 to 131.06 mm at f/4, with a half field of 31 to 9.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 1.423 | 27.481 | 2.503 | 4.962 | 46.360456 |
| 2 | 70 | 4 | not given | 15.867 | 13.037 | 3.216 | 18.692 | 46.370424 |
| 3 | 131.06 | 4 | 9.4 | 26.543 | 2.361 | 0.822 | 31.763 | 46.380496 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.976 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 67.066 | 9.01 | 1.6968 / 55.5 | element 2 |
| 3 | -353.88 | 0.12 | air |  |
| 4 | 55.758 | 5.53 | 1.6968 / 55.5 | element 3 |
| 5 | 184.608 | d5 | air |  |
| 6 | 235.238 | 1.5 | 1.883 / 40.8 | element 4 |
| 7 | 23.487 | 5.04 | air |  |
| 8 | -75.474 | 1.2 | 1.804 / 46.6 | element 5 |
| 9 | 47.273 | 3.27 | air |  |
| 10 | 40.714 | 4.88 | 1.80518 / 25.4 | element 6 |
| 11 | -46.433 | 1.86 | air |  |
| 12 | -34.117 | 0.9 | 1.79952 / 42.2 | element 7 |
| 13 | -427.842 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 143.647 | 2.5 | 1.72 / 50.2 | element 8 |
| 16 | -220.374 | 0.12 | air |  |
| 17 | 57.016 | 2.5 | 1.65844 / 50.9 | element 9 |
| 18 | 123.461 | 0.12 | air |  |
| 19 | 33.272 | 3.03 | 1.62004 / 36.3 | element 10 |
| 20 | 75.701 | 0.12 | air |  |
| 21 | 24.716 | 7.35 | 1.51742 / 52.4 | element 11 |
| 22 | -241.028 | 5.57 | 1.84666 / 23.9 | element 12 |
| 23 | 18.53 | 5.36 | air |  |
| 24 | 96.485 | 2.68 | 1.66672 / 48.3 | element 13 |
| 25 | -54.371 | d25 | air |  |
| 26 | -50.66 | 1.4 | 1.7725 / 49.6 | element 14 |
| 27 | 153.277 | 2.25 | 1.56965 / 49.4 | element 15 |
| 28 | -347.01 | 0.6 | air |  |
| 29 | 141.986 | 4.79 | 1.6485 / 53 | element 16 |
| 30 | -50.727 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131.06 | mm | 0.524 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 18.8°-62.0°, in the wrong order.
