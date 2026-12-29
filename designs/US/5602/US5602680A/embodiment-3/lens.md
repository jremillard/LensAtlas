# Zoom lens, 10 elements, 90 to 57.5 mm, f/11 to 7

- lens: US5602680A/embodiment-3
- source: US5602680A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 90 to 57.5
- f_number: 11 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 90 to 57.5 mm at f/11 to 7. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 1 | 36.03 | -10.0086 |
| 2 | 57.5 | 7 | not given | 11.52 | 15.79 | -3.689691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.41 | 1.2 | 1.72 / 54.7 | element 1 |
| 2 | 178.4 | 0.85 | 1.7985 / 22.6 | element 2 |
| 3 | -446.62 | 0.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 71.47 | 3.92 | 1.5014 / 56.3 | element 3 |
| 6 | -87.91 | 0.3 | air |  |
| 7 | 17.82 | 7.8 | 1.4952 / 79.7 | element 4 |
| 8 | -163.34 | 0.23 | air |  |
| 9 | 16.3 | 6.5 | 1.4983 / 65.1 | element 5 |
| 10 | -37.88 | 1.52 | 1.9135 / 32.5 | element 6 |
| 11 | 14.36 | 2.68 | air |  |
| 12 | 30.85 | 6 | 1.6734 / 29.3 | element 7 |
| 13 | -12.05 | 1.58 | 1.9326 / 27.9 | element 8 |
| 14 | -40.12 | 6.34 | air |  |
| 15 | -14.76 | 1.99 | 1.7725 / 49.8 | element 9 |
| 16 | 89.95 | 2.4 | air |  |
| 17 | 74.66 | 5.68 | 1.6734 / 28.9 | element 10 |
| 18 | -44 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 57.5 | mm | 0.23 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
