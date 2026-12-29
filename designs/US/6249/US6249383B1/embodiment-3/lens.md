# Zoom lens, 10 elements, 28.8 to 54.3 mm, f/4.1 to 5.77

- lens: US6249383B1/embodiment-3
- source: US6249383B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 54.3
- f_number: 4.1 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image taking optical system". It has 10 elements
with spherical surfaces only. The focal length is 28.8 to 54.3 mm at f/4.1 to 5.77. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d25 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 24.105 | 8.545 | 1.999374 |
| 2 | 39.6 | 4.87 | not given | 11.294 | 16.053 | 1.949497 |
| 3 | 54.3 | 5.77 | not given | 2 | 26.472 | 1.749309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.616 | 1.4 | 1.67003 / 47.15 | element 1 |
| 2 | 16 | 6.1 | air |  |
| 3 | -89.833 | 1.2 | 1.744 / 44.93 | element 2 |
| 4 | 90.321 | 1.1 | air |  |
| 5 | 29.006 | 3.2 | 1.70055 / 30.11 | element 3 |
| 6 | 125.79 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 32.893 | 2.4 | 1.691 / 54.75 | element 4 |
| 9 | -68.245 | 0.15 | air |  |
| 10 | 16.011 | 3.5 | 1.6228 / 56.88 | element 5 |
| 11 | 34.207 | 2.3 | air |  |
| 12 | -108.225 | 4 | 1.80518 / 25.43 | element 6 |
| 13 | 15.185 | 2.1 | air |  |
| 14 | 161.817 | 2 | 1.6398 / 34.55 | element 7 |
| 15 | -25.266 | d15 | air |  |
| 16 | 44.996 | 4.154 | 1.62396 / 32.18 | element 8 |
| 17 | -129.963 | 1.607 | air |  |
| 18 | 413.44 | 1 | 1.85 / 40.04 | element 9 |
| 19 | 64.99 | 2.981 | air |  |
| 20 | -119.252 | 1 | 1.84666 / 23.82 | element 10 |
| 21 | 92.55 | 1.626 | air |  |
| 22 | infinity | 3.5 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 15 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 39.6 | mm | 0.158 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54.3 | mm | 0.217 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
