# Camera lens, 11 elements, 100 mm, f/5.6

- lens: US4168110A/example-4
- source: US4168110A
- example: Example 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having small
distortion". It has 11 elements with spherical surfaces only. The focal length is 100 mm at f/5.6,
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
| 1 | 241.483 | 3.61 | 1.834 / 37.2 | element 1 |
| 2 | 56.89 | 10.71 | air |  |
| 3 | -3723.676 | 2.93 | 1.804 / 46.6 | element 2 |
| 4 | 227.643 | 4.53 | air |  |
| 5 | 84.819 | 6.44 | 1.80518 / 25.4 | element 3 |
| 6 | 364.197 | 64.94 | air |  |
| 7 | 67.367 | 5.37 | 1.64 / 60.1 | element 4 |
| 8 | 263.198 | 0.12 | air |  |
| 9 | 54.131 | 4.88 | 1.72916 / 54.7 | element 5 |
| 10 | 120.235 | 0.12 | air |  |
| 11 | 44.348 | 4.39 | 1.51821 / 65 | element 6 |
| 12 | 75.268 | 6.53 | air |  |
| 13 | 226.418 | 8.99 | 1.80518 / 25.4 | element 7 |
| 14 | 30.668 | 13.39 | air |  |
| 15 | 67.029 | 12.12 | 1.6223 / 53.2 | element 8 |
| 16 | -126.95 | 0.39 | air |  |
| 17 | 91.585 | 4.88 | 1.5927 / 35.3 | element 9 |
| 18 | -55.528 | 1.45 | air |  |
| 19 | -50.958 | 1.95 | 1.804 / 46.6 | element 10 |
| 20 | 49.208 | 0.78 | air |  |
| 21 | 48.151 | 3.51 | 1.6968 / 55.5 | element 11 |
| 22 | 85.963 | 84.427644 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
