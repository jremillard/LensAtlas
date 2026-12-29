# Zoom lens, 7 elements, 6.55 to 19.46 mm, f/3.6 to 6.4

- lens: US6163410A/embodiment-8
- source: US6163410A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 19.46
- f_number: 3.6 to 6.4
- half_field_deg: 30.2 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Optical system". It has 7 elements with
spherical surfaces only. The focal length is 6.55 to 19.46 mm at f/3.6 to 6.4, with a half field of
30.2 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.55 | 3.6 | 30.2 | 11.53674 | 2.09559 | 2.60453 |
| 2 | 11 | 4.8 | 17.8 | 5.9688 | 2.70333 | 7.5784 |
| 3 | 19.46 | 6.4 | 7.05 | 0.5 | 7.71887 | 8.04678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.908 | 0.7999 | 1.6968 / 55.53 | element 1 |
| 2 | 5.7662 | 1.4033 | air |  |
| 3 | 6.1102 | 1.2293 | 1.84666 / 23.78 | element 2 |
| 4 | 7.3191 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 10.7147 | 1.2317 | 1.7725 / 49.6 | element 3 |
| 7 | -202.6535 | 2.72 | air |  |
| 8 | 15.4248 | 1.6245 | 1.883 / 40.76 | element 4 |
| 9 | -7.0963 | 0.1988 | air |  |
| 10 | -6.0819 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 59.2972 | d11 | air |  |
| 12 | 15.5725 | 0.8 | 1.54814 / 45.78 | element 6 |
| 13 | 5.7769 | d13 | air |  |
| 14 | 13.2623 | 1.9556 | 1.883 / 40.76 | element 7 |
| 15 | -40.0039 | 0.1998 | air |  |
| 16 | infinity | 1.6 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.6 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.4 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.1663 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 19.46 | mm | 0.0778 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
