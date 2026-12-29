# Zoom lens, 16 elements, 51.6 to 195 mm, f/3.5 to 4.5

- lens: US4695133A/example-3
- source: US4695133A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.6 to 195
- f_number: 3.5 to 4.5
- half_field_deg: 22.75 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High range zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 51.6 to 195 mm at f/3.5 to 4.5, with a half field
of 22.75 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 3.5 | 22.75 | 0.553 | 44.338 | 2 | 62.873823 |
| 2 | 99.6 | not given | not given | 16.556 | 21.373 | 10.061 | 77.73276 |
| 3 | 195 | 4.5 | 6.35 | 35.343 | 1.125 | 45.212 | 62.925513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.87 | 2.8 | 1.70154 / 41.2 | element 1 |
| 2 | 66.65 | 8 | 1.43387 / 95.1 | element 2 |
| 3 | -88.76 | 0.1 | air |  |
| 4 | 55.3 | 4.8 | 1.48749 / 70.1 | element 3 |
| 5 | 220.49 | d5 | air |  |
| 6 | 128.9 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 33.31 | 8.72 | air |  |
| 8 | -31.98 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | -3796.77 | 0.07 | air |  |
| 10 | 164.63 | 3.7 | 1.84666 / 23.9 | element 6 |
| 11 | -56.34 | 0.59 | air |  |
| 12 | -43.48 | 1.5 | 1.618 / 63.4 | element 7 |
| 13 | -91.49 | d13 | air |  |
| 14 | 136.24 | 3.2 | 1.60311 / 60.7 | element 8 |
| 15 | -148.64 | 0.1 | air |  |
| 16 | 62.5 | 3.5 | 1.6516 / 58.6 | element 9 |
| 17 | 406.19 | 0.1 | air |  |
| 18 | 38.27 | 6.9 | 1.48749 / 70.1 | element 10 |
| 19 | -72.18 | 6.71 | 1.69895 / 30.1 | element 11 |
| 20 | 19.53 | 6.43 | 1.84666 / 23.9 | element 12 |
| 21 | 27.06 | 8.5 | air |  |
| 22 | -148.35 | 3 | 1.7352 / 41.1 | element 13 |
| 23 | -54.48 | d23 | air |  |
| 24 | 92.62 | 1.5 | 1.744 / 44.7 | element 14 |
| 25 | 25.57 | 5 | 1.56384 / 60.7 | element 15 |
| 26 | 150.85 | 0.08 | air |  |
| 27 | 37.91 | 3 | 1.6968 / 55.5 | element 16 |
| 28 | 55.36 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 99.6 | mm | 0.398 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens unit.
