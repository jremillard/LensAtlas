# Zoom lens, 16 elements, 82 mm, f/2.8

- lens: US5059007A/example-1
- source: US5059007A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82
- f_number: 2.8
- half_field_deg: 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Internally focusing zoom lens". It has 16
elements with spherical surfaces only. The focal length is 82 mm at f/2.8, with a half field of
14.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 10 | 155.59 | 17.096 | air |  |
| 11 | -220.25 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | 48.23 | 5.25 | air |  |
| 13 | -51.24 | 1.4 | 1.60311 / 60.7 | element 7 |
| 14 | 56.34 | 4.3 | 1.84666 / 23.9 | element 8 |
| 15 | -831.14 | 25.236 | air |  |
| 16 | 153.99 | 7.3 | 1.497 / 81.6 | element 9 |
| 17 | -34.05 | 1.4 | 1.834 / 37.2 | element 10 |
| 18 | -52.24 | 21.2 | air |  |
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
| 30 | 338.6 | 39.820084 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82 | mm | 0.328 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 10, 15, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
