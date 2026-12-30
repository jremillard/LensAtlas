# Zoom lens, 13 elements, 29.28 to 101.33 mm, f/3.9 to 5.8

- lens: US6353505B1/embodiment-3
- source: US6353505B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.28 to 101.33
- f_number: 3.9 to 5.8
- half_field_deg: 37.5 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 29.28 to 101.33 mm at f/3.9 to 5.8, with
a half field of 37.5 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 29.28 | 3.9 | 37.5 | 1.76 | 9.15 | 5.33 | 38.512331 |
| 2 | 50.01 | 4.6 | 22.8 | 14.58 | 5.47 | 4.18 | 47.948913 |
| 3 | 101.33 | 5.8 | 11.8 | 26.46 | 1 | 3.4 | 64.978781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.238 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 62.621 | 7.39 | 1.60311 / 60.7 | element 2 |
| 3 | -412.086 | 0.1 | air |  |
| 4 | 41.619 | 5.69 | 1.6968 / 55.5 | element 3 |
| 5 | 114.183 | d5 | air |  |
| 6 | 68.168 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 11.191 | 4.52 | air |  |
| 8 | -37.416 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 54.554 | 0.1 | air |  |
| 10 | 21.587 | 3.05 | 1.84666 / 23.8 | element 6 |
| 11 | -61.158 | 0.41 | air |  |
| 12 | -35.634 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | 72.639 | d13 | air |  |
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 17.263 | 3.54 | 1.58913 / 61.2 | 14 in the patent, element 8 |
| 16 | -83.741 | 0.1 | air | 15 in the patent |
| 17 | 20.846 | 2.35 | 1.58913 / 61.2 | 16 in the patent, element 9 |
| 18 | 58.039 | 1.85 | air | 17 in the patent |
| 19 | -18.361 | 1.5 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | -68.675 | d20 | air | 19 in the patent |
| 21 | -111.478 | 3.03 | 1.51742 / 52.4 | 20 in the patent, element 11 |
| 22 | -14.686 | 0.1 | air | 21 in the patent |
| 23 | 39.309 | 3.01 | 1.51742 / 52.4 | 22 in the patent, element 12 |
| 24 | -37.768 | 2.06 | air | 23 in the patent |
| 25 | -12.065 | 1.6 | 1.834 / 37.2 | 24 in the patent, element 13 |
| 26 | -30.273 | d26 | air | 25 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.28 | mm | 0.117 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.96 | mm | 0.192 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.96 | mm | 0.26 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
