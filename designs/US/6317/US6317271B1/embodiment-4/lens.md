# Zoom lens, 13 elements, 46 to 88 mm, f/2.8

- lens: US6317271B1/embodiment-4
- source: US6317271B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 46 to 88 mm at f/2.8, with a half field
of 25.9 to 13.6 degrees. The table gives 3 positions.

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
| 1 | 46 | 2.8 | 25.9 | 38.722 | 7.343 | 13.82 | 45.408318 |
| 2 | 63 | 2.8 | 19 | 16.525 | 12.688 | 8.475 | 50.753758 |
| 3 | 88 | 2.8 | 13.6 | 1.2 | 19.863 | 1.3 | 57.928787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.635 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 42.832 | 7.527 | air |  |
| 3 | -187.781 | 1.5 | 1.618 / 63.4 | element 2 |
| 4 | 86.15 | 0.2 | air |  |
| 5 | 62.452 | 4.72 | 1.80518 / 25.4 | element 3 |
| 6 | 204.628 | d6 | air |  |
| 7 | 92.523 | 5.5 | 1.618 / 63.4 | element 4 |
| 8 | -92.523 | 0.15 | air |  |
| 9 | 43.774 | 8.153 | 1.48749 / 70.2 | element 5 |
| 10 | -79.213 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | 114.512 | 1.38 | air |  |
| 12 | 61.155 | 6 | 1.72916 / 54.7 | element 7 |
| 13 | 199.458 | d13 | air |  |
| 14 | infinity | 2.656 | air | stop in the patent, stop |
| 15 | -57.453 | 2.5 | 1.80518 / 25.4 | 14 in the patent, element 8 |
| 16 | -33.938 | 1.3 | 1.48749 / 70.2 | 15 in the patent, element 9 |
| 17 | 40.594 | 2.56 | air | 16 in the patent |
| 18 | -91.679 | 1.3 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | 1925.707 | d19 | air | 18 in the patent |
| 20 | 112.455 | 3.865 | 1.72916 / 54.7 | 19 in the patent, element 11 |
| 21 | -51.275 | 0.15 | air | 20 in the patent |
| 22 | 101.415 | 4.029 | 1.72916 / 54.7 | 21 in the patent, element 12 |
| 23 | -58.754 | 0.719 | air | 22 in the patent |
| 24 | -41.738 | 1.5 | 1.71736 / 29.5 | 23 in the patent, element 13 |
| 25 | 227.819 | d25 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.41 | mm | 0.182 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.75 | mm | 0.203 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.93 | mm | 0.232 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
