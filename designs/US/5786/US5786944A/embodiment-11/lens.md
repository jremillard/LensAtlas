# Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-11
- source: US5786944A
- example: Embodiment 11, in text.md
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.454 | 16.747 | 29.063879 |
| 2 | 120 | 5.2 | not given | 15.322 | 6.819 | 52.073676 |
| 3 | 158 | 5.7 | not given | 19.941 | 1 | 75.73268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.48 | 4.3 | 1.7425 / 52.47 | element 1 |
| 2 | -115.645 | 0.9 | air |  |
| 3 | -121.066 | 1 | 1.67741 / 28.5 | element 2 |
| 4 | 62.78 | d4 | air |  |
| 5 | -28.888 | 1 | 1.51009 / 63.43 | element 3 |
| 6 | -116.093 | 9.3 | air |  |
| 7 | -91.771 | 2 | 1.64769 / 31.23 | element 4 |
| 8 | -33.543 | 0.5 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | 212.542 | 2.63 | 1.60881 / 58.86 | element 5 |
| 11 | -18.976 | 0.18 | air |  |
| 12 | -18.425 | 0.8 | 1.79504 / 28.39 | element 6 |
| 13 | -39.416 | d13 | air |  |
| 14 | -30.648 | 1.3 | 1.7985 / 22.6 | element 7 |
| 15 | -19.102 | 0.1 | air |  |
| 16 | -19.603 | 0.8 | 1.7545 / 51.57 | element 8 |
| 17 | 355.1 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
