# Zoom lens, 16 elements, 82 to 195 mm, f/2.8

- lens: US5059007A/example-1
- source: US5059007A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 195
- f_number: 2.8
- half_field_deg: 14.75 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Internally focusing zoom lens". It has 16
elements with spherical surfaces only. The focal length is 82 to 195 mm at f/2.8, with a half field
of 14.75 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d18 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.8 | 14.75 | 17.096 | 25.236 | 21.2 | 39.820084 |
| 2 | 135 | 2.8 | not given | 46.34 | 14.112 | 3.079 | 39.81892 |
| 3 | 195 | 2.8 | 6 | 60.828 | 0.994 | 1.709 | 39.81611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.98 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 71.06 | 0.2 | air |  |
| 3 | 70.91 | 11.3 | 1.497 / 81.6 | element 2 |
| 4 | -368.46 | 0.15 | air |  |
| 5 | 89.27 | 6.8 | 1.497 / 81.6 | element 3 |
| 6 | 970.58 | 1.824 | air |  |
| 7 | 875.81 | 3.8 | 1.84666 / 23.9 | element 4 |
| 8 | -273.99 | 0.1 | air |  |
| 9 | -273.46 | 2 | 1.72 / 43.7 | element 5 |
| 10 | 155.59 | d10 | air |  |
| 11 | -220.25 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | 48.23 | 5.25 | air |  |
| 13 | -51.24 | 1.4 | 1.60311 / 60.7 | element 7 |
| 14 | 56.34 | 4.3 | 1.84666 / 23.9 | element 8 |
| 15 | -831.14 | d15 | air |  |
| 16 | 153.99 | 7.3 | 1.497 / 81.6 | element 9 |
| 17 | -34.05 | 1.4 | 1.834 / 37.2 | element 10 |
| 18 | -52.24 | d18 | air |  |
| 19 | 56.29 | 5.21 | 1.804 / 46.6 | element 11 |
| 20 | 247.68 | 6.32 | air |  |
| 21 | 53.03 | 3.3 | 1.804 / 46.6 | element 12 |
| 22 | 120.88 | 4.15 | air |  |
| 23 | -934.2 | 4.04 | 1.80518 / 25.4 | element 13 |
| 24 | 45.07 | 21.55 | air |  |
| 25 | 173.63 | 4.89 | 1.6223 / 53.2 | element 14 |
| 26 | -68.04 | 17.28 | air |  |
| 27 | -38.44 | 3.01 | 1.7859 / 44.2 | element 15 |
| 28 | -112.76 | 5.02 | air |  |
| 29 | 68.54 | 3.8 | 1.72 / 50.2 | element 16 |
| 30 | 338.6 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object at infinity. For an object at 1.8 m the patent prints d6 = 18.208.
