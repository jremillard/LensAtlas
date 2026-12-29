# Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-6
- source: US4889416A
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.32 to 30.536
- f_number: 2.1 to 3.2
- half_field_deg: 11.4
- magnification: -0.02 to -0.0303
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Finite distance zoom lens". It has 11
elements with spherical surfaces only. The focal length is 20.32 to 30.536 mm at f/2.1 to 3.2, with
a half field of 11.4 degrees. It is used at a magnification of -0.02 to -0.0303. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.32 | 2.1 | 11.4 | 1000.739 | -0.02 | 29.029 | 14.7244 |
| 2 | 30.536 | 3.2 | 11.4 | 1019.176 | -0.0303 | 5.572 | 19.72772 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.489 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 20.79 | 4.513 | air |  |
| 3 | 22.816 | 3.22 | 1.84666 / 23.9 | element 2 |
| 4 | 252.206 | 0.613 | air |  |
| 5 | -133.762 | 2.3 | 1.7725 / 49.6 | element 3 |
| 6 | 39.685 | d6 | air |  |
| 7 | 603.718 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 46.8 | 2.612 | 1.7725 / 49.6 | element 5 |
| 9 | -71.751 | 0.371 | air |  |
| 10 | 35.386 | 2.189 | 1.834 / 37.2 | element 6 |
| 11 | 86.982 | 0.2 | air |  |
| 12 | 15.871 | 6.209 | 1.804 / 46.6 | element 7 |
| 13 | 84.161 | 1.72 | air |  |
| 14 | 551.413 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 15.372 | 2.032 | air |  |
| 16 | 28.677 | 1.4 | 1.7552 / 27.5 | element 9 |
| 17 | 12.092 | 2.858 | air |  |
| 18 | 20.595 | 3.196 | 1.8061 / 40.9 | element 10 |
| 19 | -26.817 | 0.319 | air |  |
| 20 | -20.339 | 2 | 1.62004 / 36.3 | element 11 |
| 21 | -54.761 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
