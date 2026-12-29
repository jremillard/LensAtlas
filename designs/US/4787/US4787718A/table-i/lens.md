# Zoom lens, 8 elements, 36.01 to 68.02 mm, f/2.88 to 5.26

- lens: US4787718A/table-i
- source: US4787718A
- example: Table I, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 68.02
- f_number: 2.88 to 5.26
- half_field_deg: 35.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 36.01 to 68.02 mm at f/2.88 to 5.26, with a half field
of 35.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36.01 | 2.88 | 35.28 | 6.4 | 0.1 | 13.96 | 7.094407 |
| 2 | 50 | not given | not given | 4.8 | 1.7 | 6.72 | 20.84622 |
| 3 | 68.02 | 5.26 | not given | 3.5 | 3 | 1.55 | 38.032691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.113 | 2.23 | 1.68893 / 31.2 | element 1 |
| 2 | 58.866 | 1.41 | air |  |
| 3 | -24.831 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 50.218 | d4 | air |  |
| 5 | 69.328 | 3.33 | 1.5168 / 64.2 | element 3 |
| 6 | -19.361 | 0.1 | air |  |
| 7 | 27.377 | 3.52 | 1.5168 / 64.2 | element 4 |
| 8 | -23.292 | 0.53 | air |  |
| 9 | -20.567 | 1.3 | 1.80518 / 25.5 | element 5 |
| 10 | 42.058 | d10 | air |  |
| 11 | 48.902 | 2.79 | 1.80518 / 25.2 | element 6 |
| 12 | -51.243 | d12 | air |  |
| 13 | -37.803 | 2.9 | 1.72342 / 38 | element 7 |
| 14 | -22.682 | 7.97 | air |  |
| 15 | -16.009 | 1.5 | 1.6935 / 53.3 | element 8 |
| 16 | -629.69 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | lens table of Table I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.01 | mm | 0.144 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table I in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.4 | mm | 0.051 | printed | lens table of Table I in text.md |
| f_3 | focal length | position 3 | 68.02 | mm | 0.272 | printed | lens table of Table I in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.1 | mm | 0.051 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 7.09441),
  `bf_2` (calculated 20.8462), `bf_3` (calculated 38.0327). The patent means something else, or the
  number was misread.
