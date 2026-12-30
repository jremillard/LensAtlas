# Zoom projection lens, 12 elements, 36.8 to 47.4 mm, f/2.34 to 2.76

- lens: US6636361B2/embodiment-3
- source: US6636361B2
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.8 to 47.4
- f_number: 2.34 to 2.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display
apparatus using the same". It has 12 elements with spherical surfaces only. The focal length is 36.8
to 47.4 mm at f/2.34 to 2.76. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.8 | 2.34 | not given | 8.71 | 0.9 | 9.35 | 0.6 | 0.840302 |
| 2 | 47.4 | 2.76 | not given | 1.22 | 7.13 | 6.97 | 4.24 | 0.831491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.04 | 2.36 | 1.834 / 37.2 | element 1 |
| 2 | -696.122 | 0.15 | air |  |
| 3 | 82.762 | 1.5 | 1.487 / 70.2 | element 2 |
| 4 | 20.236 | 8.31 | air |  |
| 5 | -38.521 | 1.3 | 1.581 / 55.2 | element 3 |
| 6 | -616.553 | d6 | air |  |
| 7 | 60.301 | 3.59 | 1.834 / 37.2 | element 4 |
| 8 | -86.15 | 3.5 | air |  |
| 9 | 45.137 | 5.25 | 1.596 / 59.4 | element 5 |
| 10 | -28.384 | 1.1 | 1.84 / 28.7 | element 6 |
| 11 | -99.31 | 9.19 | air |  |
| 12 | -59.23 | 1.61 | 1.773 / 49.6 | element 7 |
| 13 | -32.257 | d13 | air |  |
| 14 | -332.636 | 0.85 | 1.487 / 70.2 | element 8 |
| 15 | 27.666 | d15 | air |  |
| 16 | -15.568 | 1.54 | 1.728 / 28.5 | element 9 |
| 17 | 52.406 | 8.34 | 1.487 / 70.2 | element 10 |
| 18 | -24.55 | 0.15 | air |  |
| 19 | -168.986 | 4.63 | 1.72 / 43.7 | element 11 |
| 20 | -37.428 | d20 | air |  |
| 21 | 72.965 | 7.06 | 1.72 / 43.7 | element 12 |
| 22 | -77.213 | 12 | air |  |
| 23 | infinity | 32 | 1.516 / 64.1 |  |
| 24 | infinity | 0 | air |  |
| 25 | infinity | 0.8 | 1.52 / 65 |  |
| 26 | infinity | 0 | air |  |
| 27 | infinity | 1.7 | 1.52 / 65 |  |
| 28 | infinity | 0 | air |  |
| 29 | infinity | 0.5 | 1.52 / 65 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.8 | mm | 0.147 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 47.4 | mm | 0.19 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The drawings of the errors are for a screen at 2.8 m, focused by moving the first lens group. The
  printed spaces are for a far screen: with them the image stays in its place at both ends only for
  an object at infinity.
- The text says that the stop is in the second lens group (surfaces 7 to 12) and moves with it. Its
  place is only in the drawing.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
