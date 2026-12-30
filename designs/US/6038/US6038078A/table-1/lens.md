# Projection lens, 10 elements, 1 mm, f/1

- lens: US6038078A/table-1
- source: US6038078A
- example: Table 1, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/2.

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
| 1 | 0.9966 | 0.0359 | 1.5799 / 40 | element 1 |
| 2 | 0.4234 | 0.1009 | 1.497 / 81.5 | element 2 |
| 3 | 3.3677 | 0.0017 | air |  |
| 4 | 0.4576 | 0.0778 | 1.7432 / 49.3 | element 3 |
| 5 | 1.9944 | 0.1582 | air |  |
| 6 | 2.4751 | 0.0221 | 1.49 / 57.2 | element 4 |
| 7 | 0.259 | 0.1514 | air |  |
| 8 | 0.3616 | 0.0364 | 1.7429 / 34.5 | element 5 |
| 9 | 1.305 | 0.0378 | air |  |
| 10 | 3.9804 | 0.0193 | 1.7982 / 25.1 | element 6 |
| 11 | 0.335 | 0.1448 | air |  |
| 12 | -0.2572 | 0.0249 | 1.6727 / 32.1 | element 7 |
| 13 | 0.7018 | 0.1091 | 1.6204 / 60.3 | element 8 |
| 14 | -0.4165 | 0.0287 | air |  |
| 15 | 3.46 | 0.1005 | 1.676 / 46.2 | element 9 |
| 16 | -0.5309 | 0.0017 | air |  |
| 17 | 0.823 | 0.0622 | 1.7245 / 37.6 | element 10 |
| 18 | 8.7736 | 0.2399 | air |  |
| 19 | infinity | 0.3317 | 1.5163 / 64.1 |  |
| 20 | infinity | 0.000307 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- F-number: the patent names the range 1.8 to 2.0 for all its embodiments, not next to the table.
