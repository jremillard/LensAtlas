# Zoom lens, 10 elements, 9 to 27 mm, f/2

- lens: US4906079A/embodiment-28
- source: US4906079A
- example: Embodiment 28, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2
- half_field_deg: 25 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9 to 27 mm at f/2, with a half field of 25 to 8.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 25 | 0.719 | 0.8 | 15.063 | 0.714851 |
| 2 | 15.59 | 2 | not given | 7.951 | 1.683 | 6.948 | 0.714827 |
| 3 | 27 | 2 | 8.8 | 13.624 | 0.8 | 2.158 | 0.714747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.4152 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.658 | 0.16 | air |  |
| 3 | 33.0169 | 4.5 | 1.6968 / 55.52 | element 2 |
| 4 | 1026.561 | 0.15 | air |  |
| 5 | 29.038 | 3.6 | 1.6968 / 55.52 | element 3 |
| 6 | 145.8291 | d6 | air |  |
| 7 | 45.6729 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 8.9724 | 4 | air |  |
| 9 | -13.135 | 0.9 | 1.6968 / 55.52 | element 5 |
| 10 | 40.38 | d10 | air |  |
| 11 | 21.6314 | 2.2 | 1.84666 / 23.78 | element 6 |
| 12 | -275.4637 | d12 | air |  |
| 13 | infinity | 3.5 | air | stop |
| 14 | 17.7187 | 7.375 | 1.834 / 37.16 | element 7 |
| 15 | -53.8381 | 0.6 | air |  |
| 16 | -14.9212 | 7.1201 | 1.84666 / 23.78 | element 8 |
| 17 | 23.4647 | 0.5 | air |  |
| 18 | 65.1755 | 3.8 | 1.6968 / 55.52 | element 9 |
| 19 | -16.8916 | 0.15 | air |  |
| 20 | 21.9062 | 4.2 | 1.6968 / 55.52 | element 10 |
| 21 | -42.6375 | 5 | air |  |
| 22 | infinity | 7.9 | 1.51633 / 64.15 |  |
| 23 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 24 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 25 | infinity | 0.9 | air |  |
| 26 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 27 | infinity | 0.31 | air |  |
| 28 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 28 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | lens table of Embodiment 28 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
