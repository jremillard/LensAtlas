# Zoom lens, 14 elements, 29 to 40 mm, f/4.1 to 4.5

- lens: US5264965A/embodiment-3
- source: US5264965A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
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

| position | focal length | F-number | half field (deg) | d1 | d8 | d13 | d18 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 38 | 3 | 43.08 | 3.15 | 14.45 | 1 | 38.799594 |
| 2 | 40 | 4.5 | 28.8 | 3.15 | 26.45 | 6.26 | 11.36 | 5.54 | 38.788428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.155 | d1 | 1.7859 / 44.2 | element 1 |
| 2 | 2258.151 | 0.1 | air |  |
| 3 | 104.837 | 1.4 | 1.7725 / 49.6 | element 2 |
| 4 | 23.65 | 8.83 | air |  |
| 5 | -97.358 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 50.261 | 0.1 | air |  |
| 7 | 39.716 | 4.29 | 1.84666 / 23.9 | element 4 |
| 8 | 312.638 | d8 | air |  |
| 9 | 46.271 | 4.44 | 1.618 / 63.4 | element 5 |
| 10 | -53.701 | 0.1 | air |  |
| 11 | 29.313 | 6.21 | 1.62041 / 60.3 | element 6 |
| 12 | -30.907 | 1.1 | 1.76182 / 26.5 | element 7 |
| 13 | 71.418 | d13 | air |  |
| 14 | -197.515 | 3.6 | 1.76182 / 26.5 | element 8 |
| 15 | -15.669 | 1 | 1.7859 / 44.2 | element 9 |
| 16 | 93.118 | 0.69 | air |  |
| 17 | -128.841 | 1 | 1.834 / 37.2 | element 10 |
| 18 | 63.731 | d18 | air |  |
| 19 | 157.379 | 5.76 | 1.48749 / 70.2 | element 11 |
| 20 | -24.479 | 0.1 | air |  |
| 21 | 48.853 | 5.2 | 1.51454 / 54.7 | element 12 |
| 22 | -54.061 | 1.86 | air |  |
| 23 | -28.001 | 1.2 | 1.7859 / 44.2 | element 13 |
| 24 | -93.629 | d24 | air |  |
| 25 | -933.686 | 1.5 | 1.76182 / 26.5 | element 14 |
| 26 | 240.157 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
