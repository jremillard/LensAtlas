# Zoom lens, 5 elements, 9 to 18 mm, f/2.8

- lens: US4999007A/embodiment-11
- source: US4999007A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18
- f_number: 2.8
- half_field_deg: 25 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
with spherical surfaces only. The focal length is 9 to 18 mm at f/2.8, with a half field of 25 to
13.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 31.844 | 0.8 | 7.189 | 1.035 | 14.708724 |
| 2 | 13.5 | 2.8 | not given | 13.903 | 7.953 | 4.508 | 1.375 | 17.048952 |
| 3 | 18 | 2.8 | 13.15 | 2.512 | 16.314 | 1.092 | 1.668 | 20.17306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.2354 | 1 | 1.6968 / 56.49 | element 1 |
| 2 | 14.9589 | d2 | air |  |
| 3 | 21.1928 | 1.8046 | 1.7495 / 35.27 | element 2 |
| 4 | 127.9619 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 19.4199 | 1.5 | 1.7725 / 49.66 | element 3 |
| 7 | -21.6105 | 0.8 | air |  |
| 8 | -10.0482 | 1 | 1.7847 / 26.3 | element 4 |
| 9 | 17.8599 | d9 | air |  |
| 10 | 65.5202 | 2.1872 | 1.7859 / 44.18 | element 5 |
| 11 | -10.293 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 25.0 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
