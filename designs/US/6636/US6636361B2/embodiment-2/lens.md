# Zoom projection lens, 12 elements, 37.3 to 44.4 mm, f/2 to 2.18

- lens: US6636361B2/embodiment-2
- source: US6636361B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 37.3 to 44.4
- f_number: 2 to 2.18
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display
apparatus using the same". It has 12 elements with spherical surfaces only. The focal length is 37.3
to 44.4 mm at f/2 to 2.18. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d21 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.3 | 2 | not given | 10.37 | 10.04 | 10.02 | 0.5 | 1.550497 |
| 2 | 44.4 | 2.18 | not given | 0.97 | 10.73 | 11.47 | 7.76 | 1.553029 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.395 | 1.6 | 1.589 / 56.1 | element 1 |
| 2 | 25.163 | 6.08 | air |  |
| 3 | -102.498 | 1.5 | 1.487 / 70.2 | element 2 |
| 4 | 56.881 | 0.2 | air |  |
| 5 | 39.594 | 4.31 | 1.783 / 43 | element 3 |
| 6 | 2573.684 | d6 | air |  |
| 7 | 69.32 | 1.5 | 1.847 / 23.8 | element 4 |
| 8 | 34.035 | 0.15 | air |  |
| 9 | 35.637 | 4.48 | 1.773 / 49.6 | element 5 |
| 10 | -190.134 | 0.15 | air |  |
| 11 | 39.481 | 3.02 | 1.834 / 37.2 | element 6 |
| 12 | 104.382 | d12 | air |  |
| 13 | 57.105 | 3.01 | 1.785 / 41.5 | element 7 |
| 14 | -55.552 | 0.15 | air |  |
| 15 | -64.241 | 0.95 | 1.589 / 39.1 | element 8 |
| 16 | 21.557 | d16 | air |  |
| 17 | -16.8 | 1.54 | 1.727 / 29 | element 9 |
| 18 | 71.163 | 8.34 | 1.487 / 70.2 | element 10 |
| 19 | -24 | 0.15 | air |  |
| 20 | -355.073 | 5 | 1.658 / 50.9 | element 11 |
| 21 | -39.798 | d21 | air |  |
| 22 | 82.703 | 6.07 | 1.744 / 44.8 | element 12 |
| 23 | -88.273 | 10.5 | air |  |
| 24 | infinity | 26 | 1.516 / 64.1 |  |
| 25 | infinity | 0 | air |  |
| 26 | infinity | 0.8 | 1.76 / 55 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 0.2 | 1.5 / 65 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 2.3 | 1.49 / 65 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.3 | mm | 0.149 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 44.4 | mm | 0.178 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The drawings of the errors are for a screen at 2.8 m, focused by moving the first lens group. The
  printed spaces are for a far screen: with them the image stays in its place at both ends only for
  an object at infinity.
- Embodiment 2 is said to be like embodiment 1, where the stop is in the third lens group and moves
  with it. Its place is only in the drawing.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
