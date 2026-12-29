# Camera lens, 14 elements, 36.01 mm, f/4.5

- lens: US4917482A/example-3
- source: US4917482A
- example: Example 3, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.01
- f_number: 4.5
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system
capable of high zoom ratio and having coverage of a wide visual field". It has 14 elements with
spherical surfaces only. The focal length is 36.01 mm at f/4.5, with a half field of 32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.187 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 28.141 | 7.188 | 1.6516 / 58.5 | element 2 |
| 3 | 74.858 | 0.1 | air |  |
| 4 | 35.298 | 5.116 | 1.63854 / 55.4 | element 3 |
| 5 | 175.359 | 1.2 | air |  |
| 6 | 70.83 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 16.479 | 4 | air |  |
| 8 | -51.238 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 17.309 | 3.338 | air |  |
| 10 | 23.866 | 2.5 | 1.84666 / 23.9 | element 6 |
| 11 | 82.13 | 17.149 | air |  |
| 12 | 28.608 | 2.627 | 1.834 / 37.2 | element 7 |
| 13 | -101.002 | 0.1 | air |  |
| 14 | 18.783 | 2.041 | 1.7725 / 49.6 | element 8 |
| 15 | 41.339 | 0.637 | air |  |
| 16 | 529.593 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 30.495 | 2.769 | air |  |
| 18 | -652.591 | 1 | 1.834 / 37.2 | element 10 |
| 19 | 12.424 | 3.981 | 1.48749 / 70.2 | element 11 |
| 20 | -35.133 | 0.1 | air |  |
| 21 | 5354.456 | 1.8 | 1.53172 / 48.9 | element 12 |
| 22 | -33.165 | 5.607 | air |  |
| 23 | -74.974 | 1.3 | 1.8061 / 40.9 | element 13 |
| 24 | 43.605 | 0.698 | air |  |
| 25 | 41.879 | 5 | 1.5231 / 50.8 | element 14 |
| 26 | -45.303 | 42.316266 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.01 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.32 | mm | 0.169 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
