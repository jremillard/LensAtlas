# Camera lens, 14 elements, 22.1 mm, f/1.35

- lens: US5920433A/example-8
- source: US5920433A
- example: Example 8, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.1
- f_number: 1.35
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 14 elements with spherical surfaces only. The focal length is 22.1 mm at f/1.35, with a half
field of 39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.844 | 12 | 1.51633 / 64.2 | element 1 |
| 2 | 174.944 | 0.2 | air |  |
| 3 | 51.872 | 3.2 | 1.60311 / 60.7 | element 2 |
| 4 | 24.73 | 12.26 | air |  |
| 5 | 92.254 | 2.5 | 1.6968 / 55.5 | element 3 |
| 6 | 23.952 | 14.76 | air |  |
| 7 | 153.24 | 7.27 | 1.64769 / 33.8 | element 4 |
| 8 | -69.262 | 2.69 | air |  |
| 9 | 37.022 | 2 | 1.6968 / 55.5 | element 5 |
| 10 | 23.947 | 3.6 | air |  |
| 11 | 25.399 | 4.42 | 1.84666 / 23.8 | element 6 |
| 12 | 27.623 | 4.94 | air |  |
| 13 | -62.729 | 4.2 | 1.834 / 37.2 | element 7 |
| 14 | -28.825 | 11.65 | air |  |
| 15 | -25.729 | 2.5 | 1.84666 / 23.8 | element 8 |
| 16 | 56.708 | 14.69 | 1.6968 / 55.5 | element 9 |
| 17 | -33.863 | 0.2 | air |  |
| 18 | 93.716 | 12.08 | 1.6968 / 55.5 | element 10 |
| 19 | -86.42 | 0.19 | air |  |
| 20 | -764.222 | 4.58 | 1.6968 / 55.5 | element 11 |
| 21 | -134.065 | 14.11 | air |  |
| 22 | 177.672 | 5.86 | 1.60311 / 60.7 | element 12 |
| 23 | -220.043 | 4.7 | air |  |
| 24 | 47.441 | 5.49 | 1.51633 / 64.2 | element 13 |
| 25 | 122.99 | 7.1 | air |  |
| 26 | -43.645 | 3 | 1.51633 / 64.2 | element 14 |
| 27 | -140.619 | 7.925364 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.1 | mm | 0.0884 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
