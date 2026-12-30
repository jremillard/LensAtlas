# Zoom lens, 12 elements, 131.5 to 51 mm, f/3.6

- lens: US4192577A/embodiment-2
- source: US4192577A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 131.5 to 51
- f_number: 3.6
- half_field_deg: 9 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 131.5 to 51 mm at f/3.6, with a half
field of 9 to 23.5 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 131.5 | 3.6 | 9 | 33.96 | 3.32 | 2.5 | 43.684887 |
| 2 | 51 | 3.6 | 23.5 | 0.96 | 28.44 | 10.38 | 43.674685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.17 | 3.6 | 1.6583 / 57.3 | element 1 |
| 2 | 185.22 | 0.1 | air |  |
| 3 | 67.81 | 1.7 | 1.8052 / 25.4 | element 2 |
| 4 | 43.23 | 7.6 | 1.6228 / 57 | element 3 |
| 5 | 396.8 | d5 | air |  |
| 6 | -864.3 | 1.3 | 1.6935 / 50.3 | element 4 |
| 7 | 22.17 | 4.6 | air |  |
| 8 | -314.4 | 1.2 | 1.6583 / 58.5 | element 5 |
| 9 | 62.677 | 0.5 | air |  |
| 10 | 32.08 | 3.05 | 1.8052 / 25.4 | element 6 |
| 11 | 113.28 | d11 | air |  |
| 12 | -42.35 | 1.2 | 1.6204 / 60.3 | element 7 |
| 13 | -133.24 | d13 | air |  |
| 14 | 86.97 | 4.5 | 1.5168 / 64 | element 8 |
| 15 | -44.32 | 0.1 | air |  |
| 16 | 34.11 | 6.5 | 1.5168 / 64 | element 9 |
| 17 | -40.16 | 2 | 1.8074 / 31.6 | element 10 |
| 18 | 679.8 | 26.5 | air |  |
| 19 | 293.2 | 4 | 1.6204 / 60.3 | element 11 |
| 20 | -45.88 | 6.96 | air |  |
| 21 | -23.67 | 2 | 1.671 / 51.8 | element 12 |
| 22 | -55.19 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 51 | mm | 0.204 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
