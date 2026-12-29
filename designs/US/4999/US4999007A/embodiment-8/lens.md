# Zoom lens, 6 elements, 9 to 18.02 mm, f/2.8

- lens: US4999007A/embodiment-8
- source: US4999007A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18.02
- f_number: 2.8
- half_field_deg: 25 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
with spherical surfaces only. The focal length is 9 to 18.02 mm at f/2.8, with a half field of 25 to
13.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 30.753 | 1 | 14.911698 |
| 2 | 13.52 | 2.8 | not given | 17.651 | 7.868 | 14.911493 |
| 3 | 18.02 | 2.8 | 13.15 | 11.143 | 14.699 | 14.911272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.4933 | 1.1891 | 1.691 / 54.84 | element 1 |
| 2 | 12.669 | 1.0482 | air |  |
| 3 | 12.0453 | 3.0349 | 1.5927 / 35.29 | element 2 |
| 4 | 12.5661 | d4 | air |  |
| 5 | 25.9191 | 1.9969 | 1.72916 / 54.68 | element 3 |
| 6 | -46.7549 | d6 | air |  |
| 7 | infinity | 2.3623 | air | stop |
| 8 | 19.7612 | 1.7501 | 1.7725 / 49.66 | element 4 |
| 9 | -53.1539 | 0.6564 | air |  |
| 10 | -10.1149 | 1 | 1.78472 / 25.68 | element 5 |
| 11 | 13.5657 | 1.3194 | air |  |
| 12 | 47.9899 | 2.0438 | 1.8061 / 40.95 | element 6 |
| 13 | -9.1562 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 13.52 | mm | 0.0541 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 18.02 | mm | 0.0721 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
