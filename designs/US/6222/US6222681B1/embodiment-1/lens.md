# Zoom lens, 9 elements, 4.8 to 13 mm, f/5

- lens: US6222681B1/embodiment-1
- source: US6222681B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta, Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm at f/5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 5 | not given | 1.502 | 9.344 | 4.506 | 1 | 6.826299 |
| 2 | 8.9 | 5 | not given | 5.956 | 4.89 | 2.27 | 3.236 | 6.826827 |
| 3 | 13 | 5 | not given | 8.159 | 2.687 | 0.83 | 4.676 | 6.826816 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.719 | 0.993 | 1.81263 / 25.46 | element 1 |
| 2 | 18.599 | 1.85 | air |  |
| 3 | 42.012 | 3.299 | 1.62555 / 58.12 | element 2 |
| 4 | -66.36 | 0.2 | air |  |
| 5 | 15.036 | 2.89 | 1.77621 / 49.62 | element 3 |
| 6 | 50.573 | d6 | air |  |
| 7 | 53.294 | 0.719 | 1.8393 / 37.34 | element 4 |
| 8 | 4.66 | 2.358 | air |  |
| 9 | -11.89 | 0.733 | 1.69975 / 56.47 | element 5 |
| 10 | 8.97 | 2.499 | 1.85505 / 23.78 | element 6 |
| 11 | -128.575 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 22.613 | 2.124 | 1.74794 / 44.9 | element 7 |
| 14 | -21.664 | d14 | air |  |
| 15 | 12.175 | 1.112 | 1.85505 / 23.78 | element 8 |
| 16 | 5.03 | 3.651 | 1.62555 / 58.12 | element 9 |
| 17 | -18.086 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture is in the third group, in front of the seventh lens.
- Index: the patent says that the index is at the d line, but 7 of the 8 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
