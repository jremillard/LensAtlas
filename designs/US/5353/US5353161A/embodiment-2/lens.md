# Zoom lens, 7 elements, 169.66 to 144.29 mm, f/8.9 to 8

- lens: US5353161A/embodiment-2
- source: US5353161A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 169.66 to 144.29
- f_number: 8.9 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Variable focal length lens". It has 7
elements with spherical surfaces only. The focal length is 169.66 to 144.29 mm at f/8.9 to 8. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 |
|---|---|---|---|---|---|
| 1 | 169.66 | 8.9 | not given | 7.819 | 96.357384 |
| 2 | 154.8 | 8.3 | not given | 20.87 | 90.24072 |
| 3 | 144.29 | 8 | not given | 31.704 | 85.925053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.848 | 4.5 | 1.60342 / 38 | element 1 |
| 2 | 111.271 | 2.1 | air |  |
| 3 | -139.911 | 2 | 1.51823 / 59 | element 2 |
| 4 | 97.205 | d4 | air |  |
| 5 | 60.049 | 5 | 1.744 / 44.9 | element 3 |
| 6 | -479.256 | 16.12 | air |  |
| 7 | 42.664 | 6 | 1.618 / 63.4 | element 4 |
| 8 | -61.681 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.749 | 28.17 | air |  |
| 10 | -26.593 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -57.313 | 1 | air |  |
| 12 | -106.1 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -41.97 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169.66 | mm | 0.679 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 154.8 | mm | 0.619 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 144.29 | mm | 0.577 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
