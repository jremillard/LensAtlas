# Telephoto lens, 12 elements, 300 mm, f/4.5

- lens: US5121978A/example-4
- source: US5121978A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image blur compensating
telephotographic lens". It has 12 elements with spherical surfaces only. The focal length is 300 mm
at f/4.5, with a half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.171 | 9.3 | 1.497 / 81.6 | element 1 |
| 2 | -294.215 | 0.3 | air |  |
| 3 | 54.539 | 12.96 | 1.43387 / 95.2 | element 2 |
| 4 | 854.847 | 1.18 | air |  |
| 5 | -2403.32 | 3.7 | 1.834 / 37.2 | element 3 |
| 6 | 126.233 | 33.28 | air |  |
| 7 | 115.068 | 6.74 | 1.80518 / 25.4 | element 4 |
| 8 | -81.765 | 2.8 | 1.72 / 42 | element 5 |
| 9 | 44.52 | 4.55 | air |  |
| 10 | -3516.11 | 2.2 | 1.7725 / 49.6 | element 6 |
| 11 | 89.638 | 4 | air |  |
| 12 | 89.93 | 6.3 | 1.48749 / 70.2 | element 7 |
| 13 | -136.181 | 0.1 | air |  |
| 14 | 53.595 | 8.68 | 1.589 / 48.6 | element 8 |
| 15 | -78.856 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | 439.762 | 7.51 | air |  |
| 17 | 866.748 | 3.4 | 1.56732 / 42.8 | element 10 |
| 18 | -72.819 | 6.5 | air |  |
| 19 | -63.64 | 2.1 | 1.7725 / 49.6 | element 11 |
| 20 | 59.96 | 24.5 | air |  |
| 21 | 69.898 | 3.5 | 1.72825 / 28.5 | element 12 |
| 22 | 160.599 | 85.198045 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
