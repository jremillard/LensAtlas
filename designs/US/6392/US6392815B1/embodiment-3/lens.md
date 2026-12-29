# Zoom lens, 10 elements, 2.27 to 5.92 mm, f/1.45

- lens: US6392815B1/embodiment-3
- source: US6392815B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.27 to 5.92
- f_number: 1.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Small-sized, large-aperture, wide-angle
zoom lens". It has 10 elements with spherical surfaces only. The focal length is 2.27 to 5.92 mm at
f/1.45. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2.27 | 1.45 | not given | 17.05 | 1 | 4.798516 |
| 2 | 5.92 | 1.45 | not given | 1 | 11.88 | 4.800087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.823 | 1 | 1.73861 / 54.1 | element 1 |
| 2 | 9.23 | 5.03 | air |  |
| 3 | -86.332 | 1.8 | 1.855 / 22.2 | element 2 |
| 4 | -26.924 | 0.42 | air |  |
| 5 | -45.018 | 1 | 1.84495 / 43.5 | element 3 |
| 6 | 15.691 | d6 | air |  |
| 7 | 50.966 | 1.86 | 1.855 / 22.2 | element 4 |
| 8 | -16.436 | 3.08 | air |  |
| 9 | -7.821 | 5 | 1.855 / 27.5 | element 5 |
| 10 | 31.267 | 0.41 | air |  |
| 11 | -708.275 | 2.22 | 1.67877 / 57.6 | element 6 |
| 12 | -11.874 | 0.1 | air |  |
| 13 | 26.204 | 2.84 | 1.72636 / 55.2 | element 7 |
| 14 | -15.114 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | -9.723 | 3.58 | 1.855 / 26.2 | element 8 |
| 17 | 14.876 | 0.26 | air |  |
| 18 | 34.62 | 2.1 | 1.81668 / 46.3 | element 9 |
| 19 | -12.93 | 0.25 | air |  |
| 20 | 11.47 | 2.96 | 1.75154 / 52.8 | element 10 |
| 21 | -22.623 | 1 | air |  |
| 22 | infinity | 3.3 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.27 | mm | 0.00908 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.92 | mm | 0.0237 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
