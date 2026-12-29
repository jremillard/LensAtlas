# Zoom lens, 11 elements, 9.27 to 26.19 mm, f/2.7

- lens: US4969721A/embodiment-9
- source: US4969721A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2.7
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.27 to 26.19 mm at f/2.7, with a half field of 24.4 to
9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 9.26989 | 2.7 | 24.4 | 1 | 0.6 | 14.157 | 0.119792 |
| 2 | 15.63872 | 2.7 | not given | 8.306 | 2 | 5.451 | 0.119765 |
| 3 | 26.19005 | 2.7 | 9.1 | 13.857 | 0.6 | 1.3 | 0.119584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.6227 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 32.7895 | 0.08 | air |  |
| 3 | 34.0236 | 3.6 | 1.60311 / 60.7 | element 2 |
| 4 | -297.1367 | 0.15 | air |  |
| 5 | 27.3864 | 2.9 | 1.6968 / 55.52 | element 3 |
| 6 | 126.4442 | d6 | air |  |
| 7 | 94.1624 | 0.9 | 1.834 / 37.16 | element 4 |
| 8 | 9.3506 | 2.5 | air |  |
| 9 | -13.1959 | 0.9 | 1.7432 / 49.31 | element 5 |
| 10 | 13.1959 | 2.2 | 1.84666 / 23.78 | element 6 |
| 11 | -93.2143 | d11 | air |  |
| 12 | 47.9385 | 1.6 | 1.834 / 37.16 | element 7 |
| 13 | -98.2098 | d13 | air |  |
| 14 | infinity | 1.6 | air | stop |
| 15 | 13.8613 | 2.8 | 1.70154 / 41.21 | element 8 |
| 16 | -68.4776 | 0.46 | air |  |
| 17 | -13.7738 | 6 | 1.80518 / 25.43 | element 9 |
| 18 | 20.9102 | 0.38 | air |  |
| 19 | 54.9426 | 2.8 | 1.6968 / 55.52 | element 10 |
| 20 | -14.9352 | 0.15 | air |  |
| 21 | 31.3077 | 2.5 | 1.6968 / 55.52 | element 11 |
| 22 | -31.3077 | 13.1 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.15 |  |
| 24 | infinity | 4.8 | 1.54771 / 62.83 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 27 | infinity | 0.31 | air |  |
| 28 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.26989 | mm | 0.0371 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.156 | mm | 0.0766 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 15.63872 | mm | 0.0626 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.156 | mm | 0.0766 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 26.19005 | mm | 0.105 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.156 | mm | 0.0766 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
