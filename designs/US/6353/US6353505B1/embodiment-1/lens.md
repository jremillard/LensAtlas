# Zoom lens, 13 elements, 29.07 to 101.33 mm, f/4.1 to 5.8

- lens: US6353505B1/embodiment-1
- source: US6353505B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.07 to 101.33
- f_number: 4.1 to 5.8
- half_field_deg: 37.7 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 29.07 to 101.33 mm at f/4.1 to 5.8, with
a half field of 37.7 to 11.7 degrees. The table gives 3 positions.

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
| 1 | 29.07 | 4.1 | 37.7 | 1.81 | 9.37 | 4.32 | 37.999315 |
| 2 | 49.99 | 4.8 | 22.8 | 15.13 | 5.51 | 3.36 | 47.478151 |
| 3 | 101.33 | 5.8 | 11.7 | 28.77 | 1 | 2.69 | 61.754113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.829 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 60.203 | 7.4 | 1.60311 / 60.7 | element 2 |
| 3 | -862.771 | 0.1 | air |  |
| 4 | 42.322 | 5.3 | 1.6968 / 55.5 | element 3 |
| 5 | 113.809 | d5 | air |  |
| 6 | 49.562 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 11.232 | 4.36 | air |  |
| 8 | -41.468 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 29.517 | 0.1 | air |  |
| 10 | 20.276 | 3.05 | 1.84666 / 23.8 | element 6 |
| 11 | -71.65 | 0.81 | air |  |
| 12 | -23.914 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -106.46 | d13 | air |  |
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 14.924 | 3.9 | 1.51742 / 52.4 | 14 in the patent, element 8 |
| 16 | -43.581 | 0.1 | air | 15 in the patent |
| 17 | 25.921 | 2.4 | 1.62299 / 58.2 | 16 in the patent, element 9 |
| 18 | -552.511 | 1.59 | air | 17 in the patent |
| 19 | -15.687 | 1.5 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | -494.584 | d20 | air | 19 in the patent |
| 21 | -66.14 | 3.03 | 1.66998 / 39.3 | 20 in the patent, element 11 |
| 22 | -14.092 | 0.1 | air | 21 in the patent |
| 23 | 51.733 | 3 | 1.48749 / 70.2 | 22 in the patent, element 12 |
| 24 | -27.579 | 1.92 | air | 23 in the patent |
| 25 | -11.596 | 1.6 | 1.83481 / 42.7 | 24 in the patent, element 13 |
| 26 | -32.357 | d26 | air | 25 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.07 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.5 | mm | 0.19 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.77 | mm | 0.247 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
