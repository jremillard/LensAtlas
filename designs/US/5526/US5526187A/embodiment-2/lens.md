# Zoom lens, 10 elements, 28.997 to 74.972 mm, f/3.85 to 9.54

- lens: US5526187A/embodiment-2
- source: US5526187A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.997 to 74.972
- f_number: 3.85 to 9.54
- half_field_deg: 36.45 to 15.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SamSung Aerospace Industries, Ltd. from the patent "Wide angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 28.997 to 74.972 mm at f/3.85 to 9.54,
with a half field of 36.45 to 15.98 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.997 | 3.85 | 36.45 | 7.907 | 8.001805 |
| 2 | 74.972 | 9.54 | 15.985 | 2.53 | 46.058273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.817 | 5 | 1.755 / 52.3 | element 1 |
| 2 | -33.186 | 0.1 | air |  |
| 3 | 308.62 | 3.5 | 1.63854 / 55.5 | element 2 |
| 4 | -29.471 | 3 | air |  |
| 5 | -20.063 | 4 | 1.835 / 43 | element 3 |
| 6 | 8.449 | 3 | 1.62374 / 47.1 | element 4 |
| 7 | -40.387 | 0.1 | air |  |
| 8 | 19.836 | 5 | 1.51823 / 59 | element 5 |
| 9 | -10.334 | 5 | 1.834 / 37.3 | element 6 |
| 10 | -18.137 | 0.1 | air |  |
| 11 | 142.047 | 2.4 | 1.48749 / 70.4 | element 7 |
| 12 | -19.752 | d12 | air |  |
| 13 | -24.551 | 1.6 | 1.72825 / 28.3 | element 8 |
| 14 | -16.228 | 2.96 | air |  |
| 15 | -18.734 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | -62.166 | 5 | air |  |
| 17 | -10.881 | 1 | 1.757 / 47.7 | element 10 |
| 18 | -52.497 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.997 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 74.972 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.02 | mm | 0.184 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
