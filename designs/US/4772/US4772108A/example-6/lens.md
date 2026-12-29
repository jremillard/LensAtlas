# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-6
- source: US4772108A
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.828 | 3.454 | 1.51633 / 64.1 | element 1 |
| 2 | 44.285 | 19.812 | air |  |
| 3 | 68.78 | 13.825 | 1.804 / 46.6 | element 2 |
| 4 | -245.218 | 17.598 | air |  |
| 5 | -77.287 | 3.99 | 1.54072 / 47.2 | element 3 |
| 6 | 68.832 | 4.612 | air |  |
| 7 | -74.277 | 3.747 | 1.68893 / 31.1 | element 4 |
| 8 | 72.78 | 9.193 | 1.72916 / 54.7 | element 5 |
| 9 | -52.946 | 0.462 | air |  |
| 10 | 106.167 | 5.251 | 1.72916 / 54.7 | element 6 |
| 11 | -233.65 | 4.604 | air |  |
| 12 | -276.552 | 2.925 | 1.79952 / 42.2 | element 7 |
| 13 | 83.797 | 18.704 | air |  |
| 14 | 173.549 | 10.327 | 1.717 / 47.9 | element 8 |
| 15 | -114.597 | 80.893888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
