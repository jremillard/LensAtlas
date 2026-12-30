# Zoom projection lens, 13 elements, 37.4 to 44.5 mm, f/2 to 2.17

- lens: US6636361B2/embodiment-1
- source: US6636361B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 37.4 to 44.5
- f_number: 2 to 2.17
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is 37.4
to 44.5 mm at f/2 to 2.17. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d23 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.4 | 2 | not given | 10.34 | 9.61 | 8.78 | 0.5 | 1.521161 |
| 2 | 44.5 | 2.17 | not given | 0.96 | 10.37 | 9.93 | 7.97 | 1.514419 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.237 | 1.6 | 1.528 / 63.1 | element 1 |
| 2 | 23.946 | 6.2 | air |  |
| 3 | -112.008 | 1.5 | 1.487 / 70.2 | element 2 |
| 4 | 48.761 | 0.2 | air |  |
| 5 | 36.585 | 4.24 | 1.771 / 44.2 | element 3 |
| 6 | 373.156 | d6 | air |  |
| 7 | 78.882 | 1.6 | 1.805 / 24.9 | element 4 |
| 8 | 42.607 | 0.15 | air |  |
| 9 | 44.911 | 3.63 | 1.82 / 39.4 | element 5 |
| 10 | -308.409 | 0.15 | air |  |
| 11 | 42.044 | 4.12 | 1.773 / 49.6 | element 6 |
| 12 | -140.819 | 0.14 | air |  |
| 13 | -131.098 | 1.35 | 1.847 / 23.8 | element 7 |
| 14 | 246.28 | d14 | air |  |
| 15 | 79.72 | 2.65 | 1.821 / 38.2 | element 8 |
| 16 | -57.863 | 0.15 | air |  |
| 17 | -69.638 | 0.95 | 1.548 / 46.4 | element 9 |
| 18 | 22.874 | d18 | air |  |
| 19 | -16.86 | 1.54 | 1.728 / 28.7 | element 10 |
| 20 | 58.49 | 8.52 | 1.487 / 70.2 | element 11 |
| 21 | -24 | 0.15 | air |  |
| 22 | -2251.194 | 5.03 | 1.658 / 50.9 | element 12 |
| 23 | -43.328 | d23 | air |  |
| 24 | 87.194 | 6.02 | 1.741 / 44.9 | element 13 |
| 25 | -83.121 | 10.5 | air |  |
| 26 | infinity | 26 | 1.516 / 64.1 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 0.8 | 1.76 / 55 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 0.2 | 1.5 / 65 |  |
| 31 | infinity | 0 | air |  |
| 32 | infinity | 2.3 | 1.49 / 65 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.4 | mm | 0.15 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 44.5 | mm | 0.178 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The drawings of the errors are for a screen at 2.8 m, focused by moving the first lens group. The
  printed spaces are for a far screen: with them the image stays in its place at both ends only for
  an object at infinity.
- The text says that the stop is in the third lens group (surfaces 15 to 18) and moves with it. Its
  place is only in the drawing.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
