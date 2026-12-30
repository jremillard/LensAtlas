# Camera lens, 10 elements, 100 mm, f/2.9

- lens: US4764000A/embodiment-1
- source: US4764000A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 10 elements with spherical surfaces only. The focal length
is 100 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260.15 | 3.7 | 1.5168 / 64.12 | element 1 |
| 2 | -133.407 | 0.15 | air |  |
| 3 | 35.892 | 4.3 | 1.6935 / 51.83 | element 2 |
| 4 | 153.53 | 0.15 | air |  |
| 5 | 26.981 | 4.7 | 1.72 / 50.31 | element 3 |
| 6 | 115.553 | 0.35 | air |  |
| 7 | 141.603 | 2.5 | 1.80741 / 31.59 | element 4 |
| 8 | 19.816 | 6 | air |  |
| 9 | -156.251 | 1.5 | 1.7725 / 49.77 | element 5 |
| 10 | 63.457 | 8 | air |  |
| 11 | -32.371 | 3.5 | 1.67339 / 29.25 | element 6 |
| 12 | -24.084 | 1.42 | air |  |
| 13 | -21.908 | 3 | 1.7725 / 49.77 | element 7 |
| 14 | -25.98 | 22 | air |  |
| 15 | -24.946 | 2.5 | 1.80741 / 31.59 | element 8 |
| 16 | -38.122 | 0.15 | air |  |
| 17 | -84.095 | 3.5 | 1.5168 / 64.12 | element 9 |
| 18 | -31.289 | 0.15 | air |  |
| 19 | 74.84 | 3 | 1.5168 / 64.12 | element 10 |
| 20 | -21276.576 | 45.027702 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
