# Zoom lens, 13 elements, 35.7 to 101.6 mm, f/4.1 to 5.8

- lens: US5264965A/embodiment-1
- source: US5264965A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 101.6
- f_number: 4.1 to 5.8
- half_field_deg: 32.4 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 35.7 to 101.6 mm at f/4.1 to 5.8, with a half
field of 32.4 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.7 | 4.1 | 32.4 | 39.76 | 3.15 | 7.24 | 1 | 38.814347 |
| 2 | 50 | 4.5 | 23.6 | 23.2 | 4.37 | 6.02 | 9.46 | 38.808961 |
| 3 | 101.6 | 5.8 | 11.9 | 3.9 | 7.99 | 2.4 | 37.12 | 38.805285 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.459 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 20.986 | 8.46 | air |  |
| 3 | -177.766 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 44.415 | 0.1 | air |  |
| 5 | 32.777 | 4.12 | 1.84666 / 23.9 | element 3 |
| 6 | 86.558 | d6 | air |  |
| 7 | 34.245 | 4.41 | 1.618 / 63.4 | element 4 |
| 8 | -61.976 | 0.1 | air |  |
| 9 | 28.312 | 5.57 | 1.62041 / 60.3 | element 5 |
| 10 | -28.498 | 1.1 | 1.76182 / 26.5 | element 6 |
| 11 | 67.769 | d11 | air |  |
| 12 | 208.719 | 3.67 | 1.76182 / 26.5 | element 7 |
| 13 | -15.338 | 1.1 | 1.7859 / 44.2 | element 8 |
| 14 | 48.907 | 1.19 | air |  |
| 15 | -60.315 | 1.1 | 1.834 / 37.2 | element 9 |
| 16 | 57.317 | d16 | air |  |
| 17 | -69.892 | 3.67 | 1.48749 / 70.2 | element 10 |
| 18 | -18.193 | 0.1 | air |  |
| 19 | 37.199 | 3.82 | 1.51454 / 54.7 | element 11 |
| 20 | -87.198 | 2.38 | air |  |
| 21 | -22.549 | 1.2 | 1.7859 / 44.2 | element 12 |
| 22 | -42.365 | d22 | air |  |
| 23 | -1000 | 1.5 | 1.76182 / 26.5 | element 13 |
| 24 | 783.827 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.6 | mm | 0.406 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
