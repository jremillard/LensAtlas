# Zoom lens, 11 elements, 90 to 34.8 mm, f/11 to 4.2

- lens: US5602680A/embodiment-5
- source: US5602680A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 90 to 34.8
- f_number: 11 to 4.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 90 to 34.8 mm at f/11 to 4.2. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 1 | 32.9 | -9.408744 |
| 2 | 57.4 | 7 | not given | 12.02 | 12.54 | -3.083131 |
| 3 | 34.8 | 4.2 | not given | 31.8 | 0.41 | -0.69353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.25 | 1.2 | 1.6968 / 56.5 | element 1 |
| 2 | 53.82 | 1.6 | 1.8074 / 31.6 | element 2 |
| 3 | 406.72 | 0.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 70.06 | 4 | 1.5014 / 56.3 | element 3 |
| 6 | -107.58 | 0.3 | air |  |
| 7 | 42.72 | 3.3 | 1.4866 / 84.5 | element 4 |
| 8 | 138.65 | 0.1 | air |  |
| 9 | 20.82 | 7.5 | 1.4861 / 81.8 | element 5 |
| 10 | -209.39 | 0.2 | air |  |
| 11 | 19.18 | 6.3 | 1.4861 / 81.8 | element 6 |
| 12 | -67.16 | 3.32 | 1.9225 / 36 | element 7 |
| 13 | 13.78 | 2.73 | air |  |
| 14 | 35.07 | 7 | 1.6165 / 31 | element 8 |
| 15 | -13.24 | 2 | 1.9326 / 27.9 | element 9 |
| 16 | -49.63 | 6.5 | air |  |
| 17 | -17.31 | 2 | 1.755 / 52.3 | element 10 |
| 18 | 334.81 | 1.65 | air |  |
| 19 | 84.15 | 6 | 1.6734 / 28.9 | element 11 |
| 20 | -41.77 | d20 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 57.4 | mm | 0.23 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
