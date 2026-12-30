# Camera lens, 13 elements, 1 mm

- lens: US3953106A/table-1
- source: US3953106A
- example: Table 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical system". It has
13 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.5729 | 0.0121 | 1.6935 / 53.3 | element 1 |
| 2 | 0.5165 | 0.0243 | 1.72151 / 29.2 | element 2 |
| 3 | 1.9879 | 0.0126 | air |  |
| 4 | -1.5181 | 0.0121 | 1.6935 / 53.3 | element 3 |
| 5 | 1.8216 | 0.0134 | air |  |
| 6 | 1.0557 | 0.0267 | 1.80518 / 25.4 | element 4 |
| 7 | 3.6837 | 0.1245 | air |  |
| 8 | -2.1033 | 0.0389 | 1.48749 / 70.1 | element 5 |
| 9 | -0.4572 | 0.0202 | air |  |
| 10 | 1.2422 | 0.0146 | 1.72151 / 29.2 | element 6 |
| 11 | 0.4126 | 0.0144 | air |  |
| 12 | 0.4373 | 0.0462 | 1.6935 / 53.3 | element 7 |
| 13 | infinity | 0.0292 | air |  |
| 14 | 0.3011 | 0.0512 | 1.48749 / 70.1 | element 8 |
| 15 | -5.2238 | 0.0025 | air |  |
| 16 | 0.2964 | 0.0379 | 1.48749 / 70.1 | element 9 |
| 17 | 1.04 | 0.0406 | air |  |
| 18 | -5.5206 | 0.0162 | 1.7859 / 44.2 | element 10 |
| 19 | 0.195 | 0.0358 | 1.47069 / 67.4 | element 11 |
| 20 | 0.559 | 0.4193 | air |  |
| 21 | -0.1668 | 0.0115 | 1.713 / 54 | element 12 |
| 22 | -1.1098 | 0.0271 | air |  |
| 23 | 3.897 | 0.0427 | 1.5927 / 35.6 | element 13 |
| 24 | -0.2639 | 0.353467 | air | to the image |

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
