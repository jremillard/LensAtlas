# Zoom lens, 18 elements, 1 to 9.87 mm, f/1.6 to 2

- lens: US4749266A/example-2
- source: US4749266A
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.87
- f_number: 1.6 to 2
- half_field_deg: 28.3 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens having a large aperture and
good aberation correction over an extended zooming range". It has 18 elements with spherical
surfaces only. The focal length is 1 to 9.87 mm at f/1.6 to 2, with a half field of 28.3 to 3.19
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 28.3 | 0.095 | 1.248 | 0.122 | 2.269 | 1.913506 |
| 2 | 5.18 | not given | not given | 2.436 | 0.844 | 1.83 | 0.401 | 1.960569 |
| 3 | 9.87 | 2 | 3.19 | 3.683 | 0.095 | 1.975 | 0.1 | 1.928467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1 | 0.2 | 1.80518 / 25.4 | element 1 |
| 2 | 6.81 | 1.1 | 1.60311 / 60.7 | element 2 |
| 3 | -19.23 | 0.01 | air |  |
| 4 | 5 | 0.65 | 1.6968 / 55.5 | element 3 |
| 5 | 11.28 | d5 | air |  |
| 6 | 12.04 | 0.1 | 1.7725 / 49.6 | element 4 |
| 7 | 2.1 | 0.77 | air |  |
| 8 | -3.35 | 0.1 | 1.7725 / 49.6 | element 5 |
| 9 | 2.2 | 0.45 | 1.84666 / 23.9 | element 6 |
| 10 | 92.81 | d10 | air |  |
| 11 | 7.16 | 0.4 | 1.7725 / 49.6 | element 7 |
| 12 | -5.79 | 0.01 | air |  |
| 13 | 3.27 | 0.7 | 1.7725 / 49.6 | element 8 |
| 14 | -2.51 | 0.1 | 1.84666 / 23.9 | element 9 |
| 15 | 27.37 | d15 | air |  |
| 16 | 4.33 | 0.1 | 1.834 / 37.2 | element 10 |
| 17 | 1.5 | 0.28 | air |  |
| 18 | -1.43 | 0.1 | 1.7725 / 49.6 | element 11 |
| 19 | 4.66 | 0.3 | 1.84666 / 23.9 | element 12 |
| 20 | -3.81 | d20 | air |  |
| 21 | infinity | 0.1 | air | stop |
| 22 | 12.33 | 0.3 | 1.6968 / 55.5 | element 13 |
| 23 | -7.33 | 0.01 | air |  |
| 24 | 3.49 | 0.3 | 1.6968 / 55.5 | element 14 |
| 25 | 12.4 | 0.01 | air |  |
| 26 | 1.58 | 0.3 | 1.6968 / 55.5 | element 15 |
| 27 | 4.12 | 0.25 | air |  |
| 28 | 13.88 | 0.1 | 1.80518 / 25.4 | element 16 |
| 29 | 1.36 | 0.2 | air |  |
| 30 | 2.95 | 0.4 | 1.51633 / 64.1 | element 17 |
| 31 | -8.04 | 0.01 | air |  |
| 32 | 2.81 | 0.4 | 1.51633 / 64.1 | element 18 |
| 33 | -9.59 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 9.87 | mm | 0.0395 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.91717). The
  printed numbers are rounded.
