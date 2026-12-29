# Camera lens, 11 elements, 70 mm, f/4

- lens: US4198127A/example-1
- source: US4198127A
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 4
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system
having small distortion". It has 11 elements with spherical surfaces only. The focal length is 70 mm
at f/4, with a half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.649 | 8 | 1.72916 / 54.7 | element 1 |
| 2 | -735.3 | 0.2 | air |  |
| 3 | -5269.61 | 3 | 1.834 / 37.2 | element 2 |
| 4 | 44.106 | 13.29 | air |  |
| 5 | -203.686 | 2.8 | 1.60311 / 60.7 | element 3 |
| 6 | 178.82 | 5.36 | air |  |
| 7 | 83.982 | 6.5 | 1.80518 / 25.4 | element 4 |
| 8 | 833.236 | 61.12 | air |  |
| 9 | 97.607 | 6.2 | 1.7725 / 49.6 | element 5 |
| 10 | -208.329 | 0.2 | air |  |
| 11 | 51.744 | 8.43 | 1.713 / 53.9 | element 6 |
| 12 | 128.585 | 7 | air |  |
| 13 | -173.199 | 12 | 1.80518 / 25.4 | element 7 |
| 14 | 44.022 | 5.12 | air |  |
| 15 | 132.122 | 8.46 | 1.67 / 57.4 | element 8 |
| 16 | -75.081 | 5.75 | air |  |
| 17 | -3077.663 | 4 | 1.57845 / 41.5 | element 9 |
| 18 | -70.825 | 0.2 | air |  |
| 19 | -98.25 | 2 | 1.816 / 46.6 | element 10 |
| 20 | 65.844 | 1.2 | air |  |
| 21 | 94.611 | 4.5 | 1.804 / 46.6 | element 11 |
| 22 | -302.17 | 76.805465 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
