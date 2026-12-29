# Zoom lens, 5 elements, 5.9 to 11 mm, f/3.1 to 4.5

- lens: US6906868B2/embodiment-3
- source: US6906868B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 11
- f_number: 3.1 to 4.5
- half_field_deg: 32.1 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements with
spherical surfaces only. The focal length is 5.9 to 11 mm at f/3.1 to 4.5, with a half field of 32.1
to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.1 | 32.1 | 20.66 | 2.4 | 0.013797 |
| 2 | 8 | 3.7 | 23.8 | 15.22 | 4.46 | 0.017227 |
| 3 | 11 | 4.5 | 17.6 | 11.05 | 7.4 | 0.024533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.407 | 0.8 | 1.6779 / 55.3 | element 1 |
| 2 | 9.228 | d2 | air |  |
| 3 | 8.44 | 1.67 | 1.863 / 41.5 | element 2 |
| 4 | -926.22 | 1.95 | air |  |
| 5 | 6.494 | 2.33 | 1.70154 / 41.2 | element 3 |
| 6 | -3.799 | 0.9 | 1.80518 / 25.4 | element 4 |
| 7 | 4.022 | d7 | air |  |
| 8 | 15.274 | 2.04 | 1.834 / 37.2 | element 5 |
| 9 | -23.522 | 3.01 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
