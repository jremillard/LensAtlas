# Zoom lens, 10 elements, 83.72 to 131.65 mm

- lens: US5319495A/table-i
- source: US5319495A
- example: Table I, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 83.72 to 131.65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Company, Ltd. from the patent "Zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 83.72 to 131.65 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 83.72 | not given | not given | 122.85 | 216.0433 |
| 2 | 99.62 | not given | not given | 87.48 | 232.5073 |
| 3 | 131.65 | not given | not given | 44.65 | 263.4047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.316 | 3 | 1.8 / 47.9 | element 1 |
| 2 | 48.437 | 10.1 | air |  |
| 3 | 192.132 | 3 | 1.8 / 47.9 | element 2 |
| 4 | 75.376 | 8.56 | air |  |
| 5 | -287.895 | 3 | 1.799 / 47.9 | element 3 |
| 6 | 225.146 | 2.66 | air |  |
| 7 | 82.196 | 11.17 | 1.618 / 36.1 | element 4 |
| 8 | -175.889 | d8 | air |  |
| 9 | 103.111 | 13.48 | 1.5 / 54.9 | element 5 |
| 10 | -84.622 | 6.25 | air |  |
| 11 | -51.016 | 9 | 1.641 / 59.4 | element 6 |
| 12 | 56.948 | 22.23 | 1.642 / 59.4 | element 7 |
| 13 | -54.657 | 0.2 | air |  |
| 14 | -64.669 | 9 | 1.799 / 25 | element 8 |
| 15 | 264.366 | 3.66 | air |  |
| 16 | -321.759 | 7.42 | 1.571 / 62.2 | element 9 |
| 17 | -77.232 | 0.2 | air |  |
| 18 | -3050.969 | 7.66 | 1.657 / 58.6 | element 10 |
| 19 | -102.696 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.72 | mm | 0.335 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 99.62 | mm | 0.398 | printed | lens table of Table I in text.md |
| f_3 | focal length | position 3 | 131.65 | mm | 0.527 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 129.882). The
  patent prints spaces for this position that do not give them.
