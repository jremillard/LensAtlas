# Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6

- lens: US4198128A/embodiment-3
- source: US4198128A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 68.2 to 36
- f_number: 3.6
- half_field_deg: 17.5 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Wide angle zoom lens system". It has
8 elements with spherical surfaces only. The focal length is 68.2 to 36 mm at f/3.6, with a half
field of 17.5 to 31.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 68.2 | 3.6 | 17.5 | 1.9 | 66.222507 |
| 2 | 36 | 3.6 | 31.5 | 38.67 | 46.10695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 918 | 3.5 | 1.7495 / 50.1 | element 1 |
| 2 | -159.54 | 0.1 | air |  |
| 3 | -3589 | 2 | 1.757 / 47.7 | element 2 |
| 4 | 25.09 | 9.26 | air |  |
| 5 | 29.92 | 3.5 | 1.8082 / 25.4 | element 3 |
| 6 | 41.8 | d6 | air |  |
| 7 | 60.73 | 3 | 1.67 / 57.1 | element 4 |
| 8 | -172.17 | 0.15 | air |  |
| 9 | 23.83 | 6.3 | 1.67 / 57.1 | element 5 |
| 10 | -46.21 | 1.5 | 1.7495 / 50.1 | element 6 |
| 11 | 124.38 | 4.01 | air |  |
| 12 | -97.16 | 1.5 | 1.8052 / 25.4 | element 7 |
| 13 | 22.64 | 3.5 | air |  |
| 14 | 261.9 | 3.5 | 1.7495 / 35.2 | element 8 |
| 15 | -32.28 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
