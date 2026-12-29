# Zoom lens, 13 elements, 44.3 to 84 mm, f/2.4

- lens: US6317271B1/embodiment-5-lens-table-6
- source: US6317271B1
- example: Embodiment 5 lens table 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 44.3 to 84
- f_number: 2.4
- half_field_deg: 26.7 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 44.3 to 84 mm at f/2.4, with a half field
of 26.7 to 14.3 degrees. The table gives 3 positions.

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
| 1 | 44.3 | 2.4 | 26.7 | 40.06 | 5.582 | 10.093 | 42.584801 |
| 2 | 62.81 | 2.4 | 19 | 15.127 | 10.326 | 5.348 | 48.613434 |
| 3 | 84 | 2.4 | 14.3 | 1.2 | 14.374 | 1.3 | 56.445115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.797 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 43.584 | 7.719 | air |  |
| 3 | -163.991 | 1.5 | 1.618 / 63.4 | element 2 |
| 4 | 100.064 | 0.2 | air |  |
| 5 | 65.845 | 4.788 | 1.80518 / 25.4 | element 3 |
| 6 | 249.616 | d6 | air |  |
| 7 | 76.435 | 6.716 | 1.618 / 63.4 | element 4 |
| 8 | -95.545 | 0.15 | air |  |
| 9 | 50.707 | 9.247 | 1.48749 / 70.2 | element 5 |
| 10 | -63.083 | 1.649 | 1.80518 / 25.4 | element 6 |
| 11 | 127.349 | 0.873 | air |  |
| 12 | 52.92 | 6 | 1.7725 / 49.6 | element 7 |
| 13 | 176.499 | d13 | air |  |
| 14 | infinity | 2.434 | air | stop in the patent, stop |
| 15 | -91.988 | 4 | 1.80518 / 25.4 | 14 in the patent, element 8 |
| 16 | -41.856 | 1.3 | 1.48749 / 70.2 | 15 in the patent, element 9 |
| 17 | 33.484 | 4.647 | air | 16 in the patent |
| 18 | -41.018 | 1.3 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | -620.888 | d19 | air | 18 in the patent |
| 20 | 142.111 | 4.196 | 1.72916 / 54.7 | 19 in the patent, element 11 |
| 21 | -48.562 | 0.15 | air | 20 in the patent |
| 22 | 133.143 | 4.437 | 1.72916 / 54.7 | 21 in the patent, element 12 |
| 23 | -53.566 | 1.374 | air | 22 in the patent |
| 24 | -38.019 | 1.5 | 1.80518 / 25.4 | 23 in the patent, element 13 |
| 25 | -157.708 | d25 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.59 | mm | 0.17 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| f_2 | focal length | position 2 | 62.81 | mm | 0.251 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.61 | mm | 0.194 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| f_3 | focal length | position 3 | 84 | mm | 0.336 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.45 | mm | 0.226 | printed | lens table of Embodiment 5 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
