# Projection lens, 10 elements, 1 mm, f/1

- lens: US6038078A/table-3
- source: US6038078A
- example: Table 3, in text.md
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
| 1 | 1.5146 | 0.0358 | 1.5814 / 40.7 | element 1 |
| 2 | 0.4546 | 0.1286 | 1.497 / 81.5 | element 2 |
| 3 | 14.025 | 0.0017 | air |  |
| 4 | 0.4552 | 0.0952 | 1.7301 / 55 | element 3 |
| 5 | 1.9178 | 0.2448 | air |  |
| 6 | 97.2744 | 0.0221 | 1.5471 / 48.2 | element 4 |
| 7 | 0.2377 | 0.0727 | air |  |
| 8 | 0.3109 | 0.0385 | 1.7618 / 31.4 | element 5 |
| 9 | 2.3582 | 0.0221 | air |  |
| 10 | 2.0852 | 0.0193 | 1.7128 / 29.4 | element 6 |
| 11 | 0.3063 | 0.1173 | air |  |
| 12 | -0.2429 | 0.0248 | 1.678 / 31.6 | element 7 |
| 13 | 0.4491 | 0.0859 | 1.6204 / 60.3 | element 8 |
| 14 | -0.4456 | 0.0689 | air |  |
| 15 | 3.0482 | 0.087 | 1.656 / 52.2 | element 9 |
| 16 | -0.5046 | 0.0017 | air |  |
| 17 | 0.7529 | 0.067 | 1.7025 / 41.3 | element 10 |
| 18 | -7.3116 | 0.1661 | air |  |
| 19 | infinity | 0.3312 | 1.5163 / 64.1 |  |
| 20 | infinity | -0.000297 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- F-number: the patent names the range 1.8 to 2.0 for all its embodiments, not next to the table.
