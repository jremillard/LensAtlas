# Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.6

- lens: US6046852A/embodiment-5
- source: US6046852A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.2 to 233.6
- f_number: 4.6 to 6.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Lens system with image blur correction". It has 13
elements with spherical surfaces only. The focal length is 82.2 to 233.6 mm at f/4.6 to 6.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 82.2 | 4.6 | not given | 3.3 | 22.913 | 18.566 | 29.195237 |
| 2 | 160 | 5.81 | not given | 25.679 | 7.665 | 7.464 | 51.215762 |
| 3 | 233.6 | 6.6 | not given | 34.769 | 1.036 | 0.874 | 75.751498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.105 | 1.7 | 1.61293 / 36.96 | element 1 |
| 2 | 47.562 | 6.46 | 1.4931 / 83.58 | element 2 |
| 3 | -214.862 | 0.1 | air |  |
| 4 | 50.735 | 3.82 | 1.4931 / 83.58 | element 3 |
| 5 | 247.066 | d5 | air |  |
| 6 | -70.232 | 1.83 | 1.713 / 53.93 | element 4 |
| 7 | 33.675 | 1 | air |  |
| 8 | 20.095 | 2 | 1.51728 / 69.43 | element 5 |
| 9 | 24.008 | 2 | air |  |
| 10 | 30.117 | 1.215 | 1.51728 / 69.43 | element 6 |
| 11 | 19.468 | 1 | air |  |
| 12 | 27.326 | 2.75 | 1.67339 / 29.25 | element 7 |
| 13 | 157.462 | d13 | air | stop |
| 14 | infinity | 1.38 | air |  |
| 15 | 86.768 | 1.3 | 1.84666 / 23.82 | element 8 |
| 16 | 28.577 | 2.46 | air |  |
| 17 | 46.617 | 2.84 | 1.5168 / 64.2 | element 9 |
| 18 | -58.745 | 0.4 | air |  |
| 19 | 34.744 | 4.55 | 1.5168 / 64.2 | element 10 |
| 20 | -42.47 | d20 | air |  |
| 21 | 488.716 | 1.08 | 1.713 / 53.93 | element 11 |
| 22 | 24.791 | 1.54 | air |  |
| 23 | -153.247 | 3.48 | 1.67339 / 29.25 | element 12 |
| 24 | -17.314 | 1.13 | 1.7545 / 51.57 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.2 | mm | 0.329 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 233.6 | mm | 0.934 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
