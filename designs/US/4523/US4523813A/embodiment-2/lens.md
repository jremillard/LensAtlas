# Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8

- lens: US4523813A/embodiment-2
- source: US4523813A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 36 to 67.9 mm at f/2.8. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 36 | 2.8 | not given | 55.874 | 45.662991 |
| 2 | 67.9 | 2.8 | not given | 2.453 | 65.629916 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.466 | 2.5 | 1.713 / 53.84 | element 1 |
| 2 | 28.534 | 9.8 | air |  |
| 3 | -98.909 | 1.8 | 1.757 / 47.87 | element 2 |
| 4 | 71.192 | 2.47 | air |  |
| 5 | 56.254 | 6 | 1.8044 / 39.58 | element 3 |
| 6 | -166.469 | d6 | air |  |
| 7 | 41.962 | 4 | 1.6228 / 57.06 | element 4 |
| 8 | 390.264 | 0.1 | air |  |
| 9 | 47.444 | 4 | 1.62041 / 60.27 | element 5 |
| 10 | 131.106 | 3.5 | air |  |
| 11 | 38.063 | 7.5 | 1.6223 / 53.2 | element 6 |
| 12 | -54.587 | 1.55 | 1.7495 / 35.27 | element 7 |
| 13 | 92.907 | 2.86 | air |  |
| 14 | -103.514 | 1.53 | 1.7552 / 27.51 | element 8 |
| 15 | 25.836 | 4.76 | air |  |
| 16 | 188.291 | 4.5 | 1.834 / 37.16 | element 9 |
| 17 | -44.375 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
