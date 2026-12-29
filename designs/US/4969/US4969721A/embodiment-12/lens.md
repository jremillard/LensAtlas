# Zoom lens, 11 elements, 9.27 to 26.189 mm, f/2.7

- lens: US4969721A/embodiment-12
- source: US4969721A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.189
- f_number: 2.7
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.27 to 26.189 mm at f/2.7, with a half field of 24.4
to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27025 | 2.7 | 24.4 | 1 | 0.8 | 14.064 | 0.124289 |
| 2 | 15.5362 | 2.7 | not given | 8.08 | 2.2 | 5.583 | 0.124474 |
| 3 | 26.18947 | 2.7 | 9.1 | 13.764 | 0.8 | 1.3 | 0.124148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.782 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 37.0785 | 0.99 | air |  |
| 3 | 74.8028 | 3 | 1.60311 / 60.7 | element 2 |
| 4 | -98.6417 | 0.15 | air |  |
| 5 | 20.809 | 4 | 1.60311 / 60.7 | element 3 |
| 6 | 122.4832 | d6 | air |  |
| 7 | 49.8333 | 0.9 | 1.7725 / 49.66 | element 4 |
| 8 | 9.842 | 2.5 | air |  |
| 9 | -16.3061 | 0.9 | 1.60311 / 60.7 | element 5 |
| 10 | 43.2092 | d10 | air |  |
| 11 | 27.1559 | 2 | 1.84666 / 23.78 | element 6 |
| 12 | -41.693 | 0.17 | air |  |
| 13 | -26.1382 | 0.9 | 1.60311 / 60.7 | element 7 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 1.6 | air | stop |
| 16 | 16.9848 | 2.8 | 1.72342 / 37.95 | element 8 |
| 17 | -32.501 | 0.36 | air |  |
| 18 | -12.3173 | 6.2 | 1.80518 / 25.43 | element 9 |
| 19 | 22.4004 | 0.52 | air |  |
| 20 | -927.7583 | 2.6 | 1.60311 / 60.7 | element 10 |
| 21 | -12.9126 | 0.15 | air |  |
| 22 | 21.14 | 3.2 | 1.60311 / 60.7 | element 11 |
| 23 | -21.14 | 13.1 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.15 |  |
| 25 | infinity | 4.8 | 1.54771 / 62.83 |  |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 28 | infinity | 0.31 | air |  |
| 29 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27025 | mm | 0.0371 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.16 | mm | 0.0766 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 15.5362 | mm | 0.0621 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.16 | mm | 0.0766 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 26.18947 | mm | 0.105 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.16 | mm | 0.0766 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 18.2° ~ 48.8°, in the wrong order. The larger angle belongs to the
  short focal length.
