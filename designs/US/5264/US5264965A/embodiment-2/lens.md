# Zoom lens, 13 elements, 29 to 40 mm, f/4.1 to 4.5

- lens: US5264965A/embodiment-2
- source: US5264965A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 40
- f_number: 4.1 to 4.5
- half_field_deg: 38 to 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 29 to 40 mm at f/4.1 to 4.5, with a half field of
38 to 28.8 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 38 | 46.2 | 3.15 | 12.49 | 1 | 38.831148 |
| 2 | 40 | 4.5 | 28.8 | 28.96 | 5.59 | 10.05 | 7.47 | 38.825407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.632 | 2.91 | 1.7859 / 44.2 | element 1 |
| 2 | -1033.458 | 0.1 | air |  |
| 3 | 99.052 | 1.4 | 1.7725 / 49.6 | element 2 |
| 4 | 21.843 | 8.7 | air |  |
| 5 | -576.263 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 43.799 | 0.1 | air |  |
| 7 | 33.096 | 4.52 | 1.84666 / 23.9 | element 4 |
| 8 | 96.657 | d8 | air |  |
| 9 | 91.301 | 4.17 | 1.618 / 63.4 | element 5 |
| 10 | -44.445 | 0.1 | air |  |
| 11 | 22.373 | 6.81 | 1.62041 / 60.3 | element 6 |
| 12 | -41.386 | 1.1 | 1.76182 / 26.5 | element 7 |
| 13 | 39.226 | d13 | air |  |
| 14 | -113.807 | 3.94 | 1.76182 / 26.5 | element 8 |
| 15 | -15.667 | 1 | 1.7859 / 44.2 | element 9 |
| 16 | 49.16 | d16 | air |  |
| 17 | 166.398 | 4.94 | 1.48749 / 70.2 | element 10 |
| 18 | -25.207 | 0.1 | air |  |
| 19 | 64.127 | 4.78 | 1.51454 / 54.7 | element 11 |
| 20 | -39.296 | 1.36 | air |  |
| 21 | -24.971 | 1.2 | 1.7859 / 44.2 | element 12 |
| 22 | -103.035 | d22 | air |  |
| 23 | -500 | 1.5 | 1.71736 / 29.5 | element 13 |
| 24 | 211.943 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
