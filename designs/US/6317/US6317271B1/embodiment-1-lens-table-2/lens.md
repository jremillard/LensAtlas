# Zoom lens, 14 elements, 46 to 88 mm, f/2.8

- lens: US6317271B1/embodiment-1-lens-table-2
- source: US6317271B1
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46 to 88
- f_number: 2.8
- half_field_deg: 25.9 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 46 to 88 mm at f/2.8, with a half field
of 25.9 to 13.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 46 | 2.8 | 25.9 | 37.696 | 6.179 | 12.796 | 48.283963 |
| 2 | 63 | 2.8 | 19.1 | 15.996 | 11.109 | 7.866 | 53.214531 |
| 3 | 88 | 2.8 | 13.6 | 1.2 | 17.675 | 1.3 | 59.780883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.525 | 2.686 | 1.80518 / 25.4 | element 1 |
| 2 | 317.244 | 0.2 | air |  |
| 3 | 149.271 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 41.43 | 6.599 | air |  |
| 5 | -214.073 | 1.5 | 1.72916 / 54.7 | element 3 |
| 6 | 92.034 | 2.373 | air |  |
| 7 | 65.224 | 3.479 | 1.84666 / 23.8 | element 4 |
| 8 | 175.089 | d8 | air |  |
| 9 | 61.743 | 5.814 | 1.618 / 63.4 | element 5 |
| 10 | -97.818 | 0.2 | air |  |
| 11 | 48.846 | 7.087 | 1.48749 / 70.2 | element 6 |
| 12 | -58.92 | 1.5 | 1.80518 / 25.4 | element 7 |
| 13 | 103.986 | 0.2 | air |  |
| 14 | 50.599 | 3.109 | 1.7725 / 49.6 | element 8 |
| 15 | 98.239 | d15 | air |  |
| 16 | infinity | 2.67 | air | stop in the patent, stop |
| 17 | -58.563 | 2.393 | 1.80518 / 25.4 | 16 in the patent, element 9 |
| 18 | -37.393 | 1.3 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | 38.721 | 3.307 | air | 18 in the patent |
| 20 | -59.64 | 1.3 | 1.48749 / 70.2 | 19 in the patent, element 11 |
| 21 | -323.502 | d21 | air | 20 in the patent |
| 22 | 108.753 | 4.83 | 1.7725 / 49.6 | 21 in the patent, element 12 |
| 23 | -41.802 | 0.2 | air | 22 in the patent |
| 24 | 116.426 | 3.355 | 1.6968 / 55.5 | 23 in the patent, element 13 |
| 25 | -104.348 | 1.945 | air | 24 in the patent |
| 26 | -40.245 | 1.5 | 1.72825 / 28.5 | 25 in the patent, element 14 |
| 27 | -453.7 | d27 | air | 26 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.28 | mm | 0.193 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.21 | mm | 0.213 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.78 | mm | 0.239 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
