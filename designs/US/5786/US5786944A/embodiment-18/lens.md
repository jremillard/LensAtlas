# Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-18
- source: US5786944A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 7.759 | 16.591 | 27.562082 |
| 2 | 120 | 5.2 | not given | 17.235 | 6.647 | 50.170894 |
| 3 | 158 | 5.7 | not given | 21.169 | 1 | 74.052716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.782 | 4.9 | 1.6968 / 56.47 | element 1 |
| 2 | -126.443 | 0.9 | air |  |
| 3 | -198.873 | 1 | 1.75 / 25.14 | element 2 |
| 4 | 110.252 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -21.416 | 1 | 1.5168 / 64.2 | element 3 |
| 7 | -99.032 | 6.5 | air |  |
| 8 | -49.9 | 2.4 | 1.67339 / 29.25 | element 4 |
| 9 | -22.506 | 5.952 | air |  |
| 10 | 90.18 | 4.1 | 1.60881 / 58.86 | element 5 |
| 11 | -16.198 | 0.81 | 1.7552 / 27.51 | element 6 |
| 12 | -52.137 | d12 | air |  |
| 13 | -42.194 | 1.8 | 1.7985 / 22.6 | element 7 |
| 14 | -22.114 | 0.21 | air |  |
| 15 | -22.305 | 0.8 | 1.7545 / 51.57 | element 8 |
| 16 | 93.408 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
