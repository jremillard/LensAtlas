# Zoom lens, 11 elements, 29.003 to 84.937 mm, f/3.85 to 11.3

- lens: US5526187A/embodiment-1
- source: US5526187A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.003 to 84.937
- f_number: 3.85 to 11.3
- half_field_deg: 36.95 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SamSung Aerospace Industries, Ltd. from the patent "Wide angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 29.003 to 84.937 mm at f/3.85 to 11.3,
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
| 1 | 29.003 | 3.85 | 36.95 | 8.081 | 8.524176 |
| 2 | 84.937 | 11.3 | 15.2 | 2.5 | 54.131736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.483 | 1.56 | 1.80518 / 25.5 | element 1 |
| 2 | -33.488 | 0.47 | air |  |
| 3 | -82.617 | 3.5 | 1.63854 / 55.5 | element 2 |
| 4 | -25.355 | 1.93 | air |  |
| 5 | -16.42 | 5 | 1.8155 / 44.5 | element 3 |
| 6 | 9.975 | 3.74 | 1.71736 / 29.5 | element 4 |
| 7 | -44.864 | 0.12 | air |  |
| 8 | 15.96 | 2.5 | 1.51823 / 59 | element 5 |
| 9 | -10.749 | 3.6 | 1.834 / 37.3 | element 6 |
| 10 | -14.81 | 0.1 | air |  |
| 11 | 53.692 | 2.33 | 1.48749 / 70.4 | element 7 |
| 12 | -10.695 | 4.88 | 1.84666 / 23.8 | element 8 |
| 13 | -24.797 | d13 | air |  |
| 14 | -91.312 | 2.25 | 1.72825 / 28.3 | element 9 |
| 15 | -14.627 | 1.14 | air |  |
| 16 | -14.464 | 1.1 | 1.7725 / 49.6 | element 10 |
| 17 | 105.326 | 3.75 | air |  |
| 18 | -9.121 | 0.63 | 1.757 / 47.7 | element 11 |
| 19 | -26.268 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.003 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 84.937 | mm | 0.34 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.9 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 54.1317). The
  patent means something else, or the number was misread.
