# Zoom lens, 11 elements, 28.987 to 74.866 mm, f/3.85 to 9.95

- lens: US5526187A/embodiment-3
- source: US5526187A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.987 to 74.866
- f_number: 3.85 to 9.95
- half_field_deg: 36.95 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SamSung Aerospace Industries, Ltd. from the patent "Wide angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 28.987 to 74.866 mm at f/3.85 to 9.95,
with a half field of 36.95 to 15.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 28.987 | 3.85 | 36.95 | 6.903 | 8.004759 |
| 2 | 74.866 | 9.95 | 15.195 | 2.5 | 45.8113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.464 | 1.79 | 1.7495 / 35 | element 1 |
| 2 | -32.311 | 0.1 | air |  |
| 3 | -127.426 | 3.5 | 1.63854 / 55.5 | element 2 |
| 4 | -25.565 | 1 | air |  |
| 5 | -17.891 | 5 | 1.835 / 43 | element 3 |
| 6 | 9.029 | 4.95 | 1.69895 / 30.1 | element 4 |
| 7 | -45.408 | 0.1 | air |  |
| 8 | 15.668 | 2.5 | 1.51823 / 59 | element 5 |
| 9 | -10.452 | 4.55 | 1.834 / 37.3 | element 6 |
| 10 | -14.471 | 0.1 | air |  |
| 11 | 76.301 | 2.31 | 1.5168 / 64.2 | element 7 |
| 12 | -10.257 | 5 | 1.84666 | element 8 |
| 13 | -23.028 | d13 | air |  |
| 14 | -114.03 | 2.14 | 1.72825 / 28.3 | element 9 |
| 15 | -14.228 | 1.01 | air |  |
| 16 | -13.926 | 1.1 | 1.7725 / 49.6 | element 10 |
| 17 | 73.995 | 3.26 | air |  |
| 18 | -8.981 | 3 | 1.757 / 47.7 | element 11 |
| 19 | -32.427 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.987 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 74.866 | mm | 0.299 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.98 | mm | 0.0319 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.54 | mm | 0.182 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 75.2744),
  `bf_2` (calculated 45.8113). The patent prints spaces for this position that do not give them.
