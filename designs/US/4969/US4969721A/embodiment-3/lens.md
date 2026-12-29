# Zoom lens, 11 elements, 9.27 to 52.38 mm, f/2.8

- lens: US4969721A/embodiment-3
- source: US4969721A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.38
- f_number: 2.8
- half_field_deg: 24.35 to 4.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.27 to 52.38 mm at f/2.8, with a half field of 24.35
to 4.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 24.35 | 0.6 | 0.8 | 29.944 | 0.235496 |
| 2 | 22.04 | 2.8 | not given | 17.883 | 5.594 | 7.867 | 0.235305 |
| 3 | 52.38 | 2.8 | 4.635 | 29.244 | 0.8 | 1.3 | 0.235322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.1022 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 48.506 | 4.5 | 1.60311 / 60.7 | element 2 |
| 3 | -310.3639 | 0.15 | air |  |
| 4 | 36.22 | 3.8 | 1.6968 / 55.52 | element 3 |
| 5 | 137.5296 | d5 | air |  |
| 6 | 80.229 | 0.9 | 1.834 / 37.16 | element 4 |
| 7 | 13.9236 | 2.8 | air |  |
| 8 | -23.8032 | 0.9 | 1.6968 / 55.52 | element 5 |
| 9 | 15 | 2.3 | 1.69895 / 30.12 | element 6 |
| 10 | 61.324 | d10 | air |  |
| 11 | 55.7543 | 1.7 | 1.84666 / 23.78 | element 7 |
| 12 | -155.1359 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 11.8785 | 10.0865 | 1.8061 / 40.95 | element 8 |
| 15 | -70.5443 | 0.5 | air |  |
| 16 | -14.9386 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 13.0264 | 0.7 | air |  |
| 18 | 57.8903 | 3.2 | 1.6968 / 55.52 | element 10 |
| 19 | -16.5053 | 0.15 | air |  |
| 20 | 19.5419 | 2.3 | 1.72342 / 38.03 | element 11 |
| 21 | -1097.4735 | 4 | air |  |
| 22 | infinity | 10.1 | 1.51633 / 64.15 |  |
| 23 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 24 | infinity | 1.21 | air |  |
| 25 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.04 | mm | 0.0882 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 52.38 | mm | 0.21 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
