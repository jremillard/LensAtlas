# Zoom lens, 12 elements, 41.8 to 115.2 mm, f/4.6 to 5.8

- lens: US4822152A/embodiment-2
- source: US4822152A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.8 to 115.2
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements with spherical surfaces only. The focal length is 41.8 to 115.2 mm at
f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 41.8 | 4.6 | not given | 0.879 | 9.411 | 22.545 | 8.018028 |
| 2 | not given | not given | not given | 5.423 | 7.473 | 10.934 | 32.253879 |
| 3 | 115.2 | 5.8 | not given | 11.495 | 5.293 | 2.221 | 66.861595 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 576.703 | 1.25 | 1.84666 / 23.88 | element 1 |
| 2 | 52.295 | 3.334 | 1.6968 / 55.52 | element 2 |
| 3 | 315.082 | 0.044 | air |  |
| 4 | 34.136 | 3.503 | 1.51733 / 49.21 | element 3 |
| 5 | -145.821 | d5 | air |  |
| 6 | -46.75 | 1.18 | 1.7725 / 49.66 | element 4 |
| 7 | 15.696 | 2.931 | 1.80518 / 25.43 | element 5 |
| 8 | 57.301 | 2 | air |  |
| 9 | -38.594 | 1.141 | 1.72916 / 54.68 | element 6 |
| 10 | -54.32 | d10 | air |  |
| 11 | infinity | 1.95 | air | stop |
| 12 | 133.176 | 2.65 | 1.67603 / 38.63 | element 7 |
| 13 | -41.274 | 0.165 | air |  |
| 14 | 16.466 | 3.5 | 1.57863 / 58.93 | element 8 |
| 15 | -123.275 | 0.94 | air |  |
| 16 | -46.483 | 1.649 | 1.80518 / 25.43 | element 9 |
| 17 | 18.973 | 2.409 | air |  |
| 18 | 42.751 | 3.296 | 1.56732 / 42.83 | element 10 |
| 19 | -28.426 | d19 | air |  |
| 20 | -32.306 | 4 | 1.78472 / 25.68 | element 11 |
| 21 | -19.556 | 2.998 | air |  |
| 22 | -17.373 | 1.288 | 1.7725 / 49.66 | element 12 |
| 23 | -465.852 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.8 | mm | 0.167 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 115.2 | mm | 0.461 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Middle position: the patent prints the distances but no focal length. Calculated: 69.15 mm.
