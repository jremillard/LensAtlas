# Zoom lens, 13 elements, 44.3 to 84.5 mm, f/2.4

- lens: US6317271B1/embodiment-5
- source: US6317271B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 44.3 to 84.5
- f_number: 2.4
- half_field_deg: 26.5 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 44.3 to 84.5 mm at f/2.4, with a half
field of 26.5 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 44.3 | 2.4 | 26.5 | 41.711 | 3.328 | 9.832 | 40.177053 |
| 2 | 62.95 | 2.4 | 18.9 | 15.672 | 7.854 | 5.307 | 47.100841 |
| 3 | 84.5 | 2.4 | 14.2 | 1.2 | 11.86 | 1.3 | 55.687971 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.134 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 43.956 | 7.368 | air |  |
| 3 | -205.247 | 1.5 | 1.618 / 63.4 | element 2 |
| 4 | 87.05 | 0.2 | air |  |
| 5 | 62.085 | 4.716 | 1.80518 / 25.4 | element 3 |
| 6 | 188.288 | d6 | air |  |
| 7 | 75.309 | 6.747 | 1.618 / 63.4 | element 4 |
| 8 | -93.631 | 0.15 | air |  |
| 9 | 44.055 | 9.669 | 1.48749 / 70.2 | element 5 |
| 10 | -64.97 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | 111.79 | 5.098 | air |  |
| 12 | 55.165 | 6 | 1.804 / 46.6 | element 7 |
| 13 | 154.812 | d13 | air |  |
| 14 | infinity | 2.586 | air | stop in the patent, stop |
| 15 | -80.675 | 4 | 1.80518 / 25.4 | 14 in the patent, element 8 |
| 16 | -35.953 | 1.3 | 1.48749 / 70.2 | 15 in the patent, element 9 |
| 17 | 35.953 | 4.111 | air | 16 in the patent |
| 18 | -49.865 | 1.3 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | 1734.924 | d19 | air | 18 in the patent |
| 20 | 149.026 | 3.802 | 1.72916 / 54.7 | 19 in the patent, element 11 |
| 21 | -51.575 | 0.15 | air | 20 in the patent |
| 22 | 95.263 | 4.957 | 1.72916 / 54.7 | 21 in the patent, element 12 |
| 23 | -50.939 | 0.797 | air | 22 in the patent |
| 24 | -37.612 | 1.5 | 1.76182 / 26.5 | 23 in the patent, element 13 |
| 25 | -1151.998 | d25 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.18 | mm | 0.161 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 62.95 | mm | 0.252 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.1 | mm | 0.188 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 84.5 | mm | 0.338 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.69 | mm | 0.223 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
