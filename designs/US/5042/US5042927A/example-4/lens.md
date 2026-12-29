# Zoom lens, 11 elements, 82.8 to 192.98 mm

- lens: US5042927A/example-4
- source: US5042927A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.8 to 192.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 82.8 to 192.98 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.8 | not given | not given | 1.59 | 22.35 | 0.45 | 18.93 | 39.979938 |
| 2 | 135.82 | not given | not given | 27.45 | 11.48 | 11.32 | 10.37 | 48.52136 |
| 3 | 192.98 | not given | not given | 42 | 4.73 | 18.07 | 1.28 | 57.599709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.29 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 37.34 | 0.45 | air |  |
| 3 | 39.64 | 5 | 1.6516 / 58.5 | element 2 |
| 4 | -4800.15 | d4 | air |  |
| 5 | -54.84 | 1.2 | 1.801 / 35 | element 3 |
| 6 | 23.5 | 1 | air |  |
| 7 | 25.39 | 3 | 1.84666 / 23.9 | element 4 |
| 8 | 539.21 | d8 | air |  |
| 9 | -125.69 | 1.2 | 1.84666 / 23.9 | element 5 |
| 10 | 81.08 | 4.5 | 1.51118 / 51 | element 6 |
| 11 | -27.8 | d11 | air |  |
| 12 | 35.2 | 3.2 | 1.54814 / 45.8 | element 7 |
| 13 | -85.53 | 1.4 | air |  |
| 14 | -30.47 | 1.2 | 1.84666 / 23.9 | element 8 |
| 15 | -51.49 | 0.15 | air |  |
| 16 | -85.72 | 2.5 | 1.51118 / 51 | element 9 |
| 17 | -35.59 | d17 | air |  |
| 18 | -95.81 | 2.5 | 1.80518 / 25.4 | element 10 |
| 19 | -26.29 | 1.2 | 1.7725 / 49.6 | element 11 |
| 20 | 37.15 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.8 | mm | 0.331 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 135.82 | mm | 0.543 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 192.98 | mm | 0.772 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
