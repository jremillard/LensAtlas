# Zoom lens, 16 elements, 28.801 to 132.316 mm

- lens: US4523814A/example-2
- source: US4523814A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.801 to 132.316
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 28.801 to 132.316 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.801 | not given | not given | 1.2 | 19.21 | 17.82 | 37.161331 |
| 2 | 49.996 | not given | not given | 14.85 | 11.91 | 9.58 | 49.648793 |
| 3 | 103.041 | not given | not given | 31.88 | 5.27 | 2.42 | 65.673063 |
| 4 | 132.316 | not given | not given | 42.18 | 3.2 | 0.8 | 58.727415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270.359 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 66.762 | 1.4 | air |  |
| 3 | 68.597 | 9.39 | 1.72916 / 54.7 | element 2 |
| 4 | -1277.45 | 0.15 | air |  |
| 5 | 66.3 | 6 | 1.816 / 46.6 | element 3 |
| 6 | 218.7 | d6 | air |  |
| 7 | 242.198 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 18.768 | 5.7 | air |  |
| 9 | -117.78 | 1.3 | 1.83481 / 42.7 | element 5 |
| 10 | 50.845 | 0.1 | air |  |
| 11 | 28.598 | 7.41 | 1.80518 / 25.4 | element 6 |
| 12 | -28.598 | 1.2 | 1.883 / 40.8 | element 7 |
| 13 | 79.199 | d13 | air |  |
| 14 | 27.3 | 2 | 1.80518 / 25.4 | element 8 |
| 15 | 23.37 | 2 | air |  |
| 16 | 35 | 3.3 | 1.7725 / 49.7 | element 9 |
| 17 | 349.704 | d17 | air |  |
| 18 | 29.989 | 4.5 | 1.618 / 63.4 | element 10 |
| 19 | 6450 | 2.69 | air |  |
| 20 | -31.514 | 1.2 | 1.80518 / 25.4 | element 11 |
| 21 | -226.05 | 0.2 | air |  |
| 22 | 34.871 | 8.8 | 1.56873 / 63.2 | element 12 |
| 23 | -54.3 | 0.3 | air |  |
| 24 | 118.902 | 1.3 | 1.83481 / 42.7 | element 13 |
| 25 | 25.97 | 2.3 | air |  |
| 26 | 39.9 | 4.88 | 1.48749 / 70.1 | element 14 |
| 27 | -59.8 | 0.2 | air |  |
| 28 | 136.11 | 5.06 | 1.6727 / 32.1 | element 15 |
| 29 | -37.2 | 4.42 | air |  |
| 30 | -19.6 | 1.3 | 1.883 / 40.8 | element 16 |
| 31 | -65.243 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.801 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.996 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 103.041 | mm | 0.412 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 132.316 | mm | 0.529 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints no focal length for position 2 and 3.
