# Zoom lens, 13 elements, 39.5 to 102.7 mm, f/4.65 to 6.55

- lens: US5194991A/embodiment-1
- source: US5194991A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.5 to 102.7
- f_number: 4.65 to 6.55
- half_field_deg: 28.7 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 39.5 to 102.7 mm at f/4.65 to 6.55, with a half field
of 28.7 to 11.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 39.5 | 4.65 | 28.7 | 2.55 | 18.85 | 8.239972 |
| 2 | 102.7 | 6.55 | 11.9 | 17.59 | 2.82 | 54.64391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.267 | 1.4 | 1.834 / 37.16 | element 1 |
| 2 | 28.8331 | 0.71 | air |  |
| 3 | 28.2651 | 3.4 | 1.603 / 65.48 | element 2 |
| 4 | 102.8707 | 0.2 | air |  |
| 5 | 29.0721 | 3.8 | 1.55671 / 58.68 | element 3 |
| 6 | -339.3697 | d6 | air |  |
| 7 | -19.5695 | 1.4 | 1.795 / 45.29 | element 4 |
| 8 | 33.4856 | 0.55 | air |  |
| 9 | 32.5005 | 2.5 | 1.78472 / 25.68 | element 5 |
| 10 | -70.3092 | 0.5 | air |  |
| 11 | -97.0891 | 1.4 | 1.691 / 54.84 | element 6 |
| 12 | -1305.1334 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -133.7972 | 2.25 | 1.63636 / 35.37 | element 7 |
| 15 | -18.7647 | 0.2 | air |  |
| 16 | 38.5688 | 2.5 | 1.6223 / 53.2 | element 8 |
| 17 | -44.5886 | 0.85 | air |  |
| 18 | -16.5161 | 1.25 | 1.74 / 28.29 | element 9 |
| 19 | 33.1126 | 0.24 | air |  |
| 20 | 39.7549 | 3.25 | 1.62299 / 58.14 | element 10 |
| 21 | -16.546 | d21 | air |  |
| 22 | -23.9539 | 2.95 | 1.7847 / 26.3 | element 11 |
| 23 | -17.3716 | 0.86 | air |  |
| 24 | -24.3055 | 1.3 | 1.72916 / 54.68 | element 12 |
| 25 | -33.183 | 2.1 | air |  |
| 26 | -18.2661 | 1.3 | 1.72916 / 54.68 | element 13 |
| 27 | -304.9233 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 102.7 | mm | 0.411 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
