# Projection lens, 9 elements, 59.661 mm, f/4

- lens: US5390048A/table-4
- source: US5390048A
- example: Table 4, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.661
- f_number: 4
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 9 elements with spherical surfaces only. The
focal length is 59.661 mm at f/4, with a half field of 30.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.383 | 9 | 1.51825 / 63.8 | element 1 |
| 2 | 1845.534 | 0.2 | air |  |
| 3 | 93.695 | 3 | 1.59143 / 61 | element 2 |
| 4 | 47.121 | 14.7 | air |  |
| 5 | 113.826 | 3 | 1.6966 / 53.1 | element 3 |
| 6 | 47.82 | 45 | air |  |
| 7 | 256.091 | 2 | 1.6966 / 53.1 | element 4 |
| 8 | 23.674 | 7.5 | 1.62408 / 36.1 | element 5 |
| 9 | 259.917 | 64.17 | air |  |
| 10 | -159.699 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 165.767 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -75.809 | 0.3 | air |  |
| 13 | -285.46 | 6.7 | 1.48915 / 70.3 | element 8 |
| 14 | -98.567 | 0.2 | air |  |
| 15 | 281.125 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -91.824 | 166.433107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.661 | mm | 0.239 | printed | lens table of Table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 166.431 | mm | 0.666 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
