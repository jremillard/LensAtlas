# Camera lens, 12 elements, 82 mm, f/4.5

- lens: US4395092A/lens-table-1
- source: US4395092A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82
- f_number: 4.5
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact telephoto zoom lens".
It has 12 elements with spherical surfaces only. The focal length is 82 mm at f/4.5, with a half
field of 15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.373 | 3.95 | 1.51633 / 64.1 | element 1 |
| 2 | 284.393 | 0.1 | air |  |
| 3 | 69.12 | 2.3 | 1.80518 / 25.4 | element 2 |
| 4 | 46.684 | 8.05 | 1.48749 / 70.1 | element 3 |
| 5 | -1885.831 | 4.409 | air |  |
| 6 | -161.88 | 1.7 | 1.6968 / 55.5 | element 4 |
| 7 | 46.01 | 4.45 | air |  |
| 8 | -60 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 40.111 | 3.8 | 1.80518 / 25.4 | element 6 |
| 10 | -1590 | 30.98 | air |  |
| 11 | 114.3 | 5 | 1.58913 / 61 | element 7 |
| 12 | -42.52 | 1.6 | 1.80518 / 25.4 | element 8 |
| 13 | -83 | 11.897 | air |  |
| 14 | 39.214 | 4.1 | 1.58913 / 61 | element 9 |
| 15 | -2275 | 1.79 | air |  |
| 16 | -269.221 | 2.1 | 1.80518 / 25.4 | element 10 |
| 17 | 269.221 | 32.87 | air |  |
| 18 | 71.7 | 3.5 | 1.62588 / 35.7 | element 11 |
| 19 | -265 | 8.45 | air |  |
| 20 | -30.398 | 1.7 | 1.8061 / 40.9 | element 12 |
| 21 | -79.717 | 55.391886 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82 | mm | 0.328 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
