# Zoom lens, 7 elements, 170.11 to 144.54 mm, f/8.9 to 8

- lens: US5353161A/embodiment-1
- source: US5353161A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 170.11 to 144.54
- f_number: 8.9 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Variable focal length lens". It has 7
elements with spherical surfaces only. The focal length is 170.11 to 144.54 mm at f/8.9 to 8. The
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
| 1 | 170.11 | 8.9 | not given | 7.69 | 94.144735 |
| 2 | 155.12 | 8.3 | not given | 21.783 | 88.34067 |
| 3 | 144.54 | 8 | not given | 33.471 | 84.244984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.894 | 4.5 | 1.62004 / 36.3 | element 1 |
| 2 | 113.525 | 2.1 | air |  |
| 3 | -153.949 | 2 | 1.51742 / 52.2 | element 2 |
| 4 | 85.933 | d4 | air |  |
| 5 | 60.875 | 5 | 1.744 / 44.9 | element 3 |
| 6 | -460.386 | 16.12 | air |  |
| 7 | 43.284 | 6 | 1.618 / 63.4 | element 4 |
| 8 | -64.515 | 1.5 | 1.71736 / 29.5 | element 5 |
| 9 | 36.963 | 28.67 | air |  |
| 10 | -26.798 | 2 | 1.58904 / 53.2 | element 6 |
| 11 | -58.238 | 1 | air |  |
| 12 | -101.572 | 6.5 | 1.72825 / 28.3 | element 7 |
| 13 | -41.523 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 170.11 | mm | 0.68 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 155.12 | mm | 0.62 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 144.54 | mm | 0.578 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
