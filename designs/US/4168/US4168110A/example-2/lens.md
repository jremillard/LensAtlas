# Camera lens, 11 elements, 100 mm, f/4.5

- lens: US4168110A/example-2
- source: US4168110A
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having small
distortion". It has 11 elements with spherical surfaces only. The focal length is 100 mm at f/4.5,
with a half field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.739 | 4.27 | 1.834 / 37.2 | element 1 |
| 2 | 57.389 | 14.27 | air |  |
| 3 | -562.548 | 3.05 | 1.50048 / 65.9 | element 2 |
| 4 | 243.04 | 3.17 | air |  |
| 5 | 81.441 | 7.56 | 1.80518 / 25.4 | element 3 |
| 6 | 182.353 | 76.15 | air |  |
| 7 | 75.91 | 6.95 | 1.6968 / 55.5 | element 4 |
| 8 | 355.164 | 0.12 | air |  |
| 9 | 46.506 | 6.71 | 1.72916 / 54.7 | element 5 |
| 10 | 100.679 | 0.12 | air |  |
| 11 | 50.31 | 4.88 | 1.51633 / 64.1 | element 6 |
| 12 | 73.459 | 4.31 | air |  |
| 13 | 168.928 | 6.16 | 1.80518 / 25.4 | element 7 |
| 14 | 31.337 | 9.28 | air |  |
| 15 | 64.957 | 6.05 | 1.58913 / 61.1 | element 8 |
| 16 | 1698.41 | 7.24 | air |  |
| 17 | 2605.318 | 4.88 | 1.5927 / 35.3 | element 9 |
| 18 | -49.246 | 1.78 | air |  |
| 19 | -46.725 | 2.68 | 1.6968 / 55.5 | element 10 |
| 20 | 43.836 | 1.44 | air |  |
| 21 | 49.137 | 5.49 | 1.64 / 60.1 | element 11 |
| 22 | -259.493 | 87.292708 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
