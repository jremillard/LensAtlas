# Camera lens, 14 elements, 36.01 mm, f/4.1

- lens: US4917482A/example-2
- source: US4917482A
- example: Example 2, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.01
- f_number: 4.1
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system
capable of high zoom ratio and having coverage of a wide visual field". It has 14 elements with
spherical surfaces only. The focal length is 36.01 mm at f/4.1, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.441 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 29.89 | 6.615 | 1.62041 / 60.3 | element 2 |
| 3 | 76.291 | 0.1 | air |  |
| 4 | 37.837 | 5.086 | 1.60311 / 60.7 | element 3 |
| 5 | 207.595 | 1.15 | air |  |
| 6 | 63.413 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 15.586 | 4.478 | air |  |
| 8 | -39.259 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 20.976 | 3.073 | air |  |
| 10 | 28.299 | 2.507 | 1.80518 / 25.4 | element 6 |
| 11 | 1922.312 | 16.49 | air |  |
| 12 | 60.074 | 1.941 | 1.834 / 37.2 | element 7 |
| 13 | -138.475 | 0.1 | air |  |
| 14 | 21.836 | 2.6 | 1.7725 / 49.6 | element 8 |
| 15 | 164.256 | 0.461 | air |  |
| 16 | -131.039 | 1.1 | 1.80518 / 25.4 | element 9 |
| 17 | 57.905 | 5.5 | air |  |
| 18 | 102.847 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 13.921 | 4.341 | 1.48749 / 70.2 | element 11 |
| 20 | -36.612 | 0.166 | air |  |
| 21 | 300.282 | 2.1 | 1.54072 / 47.2 | element 12 |
| 22 | -39.912 | 8.472 | air |  |
| 23 | -159.701 | 1.3 | 1.8061 / 40.9 | element 13 |
| 24 | 28.889 | 0.611 | air |  |
| 25 | 28.104 | 3.664 | 1.58144 / 40.7 | element 14 |
| 26 | -321.541 | 37.76965 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.01 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.77 | mm | 0.151 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
