# Zoom lens, 15 elements, 12.9 mm, f/1.4

- lens: US4490017A/example-1
- source: US4490017A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High-speed zoom lens". It has 15
elements with spherical surfaces only. The focal length is 12.9 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.993 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 52.754 | 7.5 | 1.62041 / 60.3 | element 2 |
| 3 | -312.4 | 0.1 | air |  |
| 4 | 47.092 | 5.73 | 1.713 / 53.8 | element 3 |
| 5 | 163.954 | 1.96 | air |  |
| 6 | 320 | 1.2 | 1.6968 / 55.5 | element 4 |
| 7 | 17.239 | 4.48 | air |  |
| 8 | -52.2 | 1.2 | 1.734 / 51.5 | element 5 |
| 9 | 25.2 | 1.82 | air |  |
| 10 | 27.5 | 2.8 | 1.84666 / 23.9 | element 6 |
| 11 | 270.359 | 32.92 | air |  |
| 12 | -30.207 | 1.2 | 1.48749 / 70.1 | element 7 |
| 13 | -1381.595 | 8.09 | air |  |
| 14 | 85.349 | 4.19 | 1.62041 / 60.3 | element 8 |
| 15 | -43.45 | 0.1 | air |  |
| 16 | 44.03 | 3.59 | 1.734 / 51.5 | element 9 |
| 17 | -684.351 | 0.1 | air |  |
| 18 | 24.854 | 2.8 | 1.7725 / 49.7 | element 10 |
| 19 | 60 | 3.31 | air |  |
| 20 | -65.5 | 1.2 | 1.84666 / 23.9 | element 11 |
| 21 | 41.418 | 2.54 | air |  |
| 22 | 23.27 | 5.18 | 1.55963 / 61.2 | element 12 |
| 23 | -96.56 | 1.3 | air |  |
| 24 | 20.983 | 1.5 | 1.84666 / 23.9 | element 13 |
| 25 | 11.525 | 6.19 | air |  |
| 26 | 472 | 1.49 | 1.68893 / 31.1 | element 14 |
| 27 | -106.3 | 1.25 | air |  |
| 28 | 19.696 | 2.18 | 1.58144 / 40.8 | element 15 |
| 29 | 74.2 | 14.670466 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.0516 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- This is the shortest focal length of a zoom lens that goes to 73. The patent prints the spaces for
  this setting only, and an F-number of 1.6 for the longest focal length.
