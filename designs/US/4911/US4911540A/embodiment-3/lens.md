# Zoom lens, 7 elements, 10 to 25 mm, f/2.7

- lens: US4911540A/embodiment-3
- source: US4911540A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 2.7
- half_field_deg: 22.9 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 10 to 25 mm at f/2.7, with a half field of 22.9 to 9.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 0.8 | 16.324 | 0.265176 |
| 2 | 16 | 2.7 | not given | 8.658 | 1.658 | 7.408 | 0.265388 |
| 3 | 25 | 2.7 | 9.5 | 15.624 | 0.8 | 1.3 | 0.265128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.6645 | 3.5 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 191.1413 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 12.5335 | 2.4 | air |  |
| 5 | -25.3546 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 37.8426 | d6 | air |  |
| 7 | 25.7853 | 1.9 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.7102 | 4.806 | 1.7725 / 49.66 | element 5 |
| 11 | -14.9416 | 0.25 | air |  |
| 12 | -9.6854 | 2.0698 | 1.84666 / 23.78 | element 6 |
| 13 | 9.6854 | 1.1163 | air |  |
| 14 | 25.2106 | 4.1184 | 1.85026 / 32.28 | element 7 |
| 15 | -10.1394 | 4 | air |  |
| 16 | infinity | 9.4 | 1.51633 / 64.15 |  |
| 17 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 20 | infinity | 0.31 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
