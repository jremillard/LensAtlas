# Zoom lens, 11 elements, 67 to 194 mm

- lens: US4623226A/embodiment-2
- source: US4623226A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67 to 194
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having three lens
groups". It has 11 elements with spherical surfaces only. The focal length is 67 to 194 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.22 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 67 | 4 | not given | 1.8162 | 40.534 | 38.597551 |
| 2 | 114 | 4 | not given | 25.343 | 26.713 | 38.598651 |
| 3 | 194 | 4 | not given | 39.163 | 3.187 | 38.601848 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 331.205 | 5 | 1.48749 / 70.2 | element 1 |
| 2 | -152.983 | 0.12 | air |  |
| 3 | 74.861 | 7.2 | 1.48749 / 70.2 | element 2 |
| 4 | -126.858 | 2.45 | 1.78472 / 25.7 | element 3 |
| 5 | -738.749 | d5 | air |  |
| 6 | 838.724 | 1.45 | 1.8061 / 41 | element 4 |
| 7 | 37.634 | 4 | air |  |
| 8 | -39.9 | 1.45 | 1.72 / 46 | element 5 |
| 9 | 39.504 | 3.7 | 1.84666 / 23.9 | element 6 |
| 10 | -154.122 | d10 | air |  |
| 11 | 48.32 | 4.2 | 1.617 / 62.8 | element 7 |
| 12 | -98.09 | 0.44 | air |  |
| 13 | 41.795 | 5.08 | 1.6228 / 57.1 | element 8 |
| 14 | 174.102 | 1.58 | air |  |
| 15 | -107.717 | 3.32 | 1.92286 / 21.3 | element 9 |
| 16 | 314.89 | 48.93 | air |  |
| 17 | -18.624 | 2.5 | 1.8061 / 41 | element 10 |
| 18 | -36.97 | 0.15 | air |  |
| 19 | 117.017 | 5 | 1.58267 / 46.3 | element 11 |
| 20 | -48.869 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67 | mm | 0.268 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 114 | mm | 0.456 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed between surfaces 12 and 13.
