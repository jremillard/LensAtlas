# Zoom lens, 11 elements, 90 to 34.9 mm, f/11 to 4.3

- lens: US5602680A/embodiment-6
- source: US5602680A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 90 to 34.9
- f_number: 11 to 4.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 90 to 34.9 mm at f/11 to 4.3. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d1 | d4 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 1 | 1.45 | 34.65 | -10.050014 |
| 2 | 57.5 | 7 | not given | 10.26 | 12.15 | 14.68 | -3.703514 |
| 3 | 34.9 | 4.3 | not given | 2.98 | 31.33 | 2.79 | -1.294829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | -42.17 | 1.02 | 1.6968 / 56.5 | element 1 |
| 3 | 78.08 | 1.6 | 1.8052 / 25.4 | element 2 |
| 4 | 1424.7 | d4 | air |  |
| 5 | 59.3 | 4.5 | 1.5014 / 56.3 | element 3 |
| 6 | -115.27 | 0.3 | air |  |
| 7 | 46.96 | 2.8 | 1.4866 / 84.5 | element 4 |
| 8 | 211.62 | 0.85 | air |  |
| 9 | 21.76 | 9.14 | 1.4565 / 90.8 | element 5 |
| 10 | -196.2 | 0.24 | air |  |
| 11 | 19.28 | 6.31 | 1.4565 / 90.8 | element 6 |
| 12 | -65.23 | 3.36 | 1.9135 / 32.5 | element 7 |
| 13 | 14.38 | 2.73 | air |  |
| 14 | 34.02 | 7.42 | 1.6734 / 29.3 | element 8 |
| 15 | -14.17 | 1.67 | 1.9135 / 32.5 | element 9 |
| 16 | -73.8 | 5.21 | air |  |
| 17 | -17.11 | 1.1 | 1.755 / 52.3 | element 10 |
| 18 | 194.8 | 1.34 | air |  |
| 19 | 78.78 | 5.5 | 1.6734 / 29.3 | element 11 |
| 20 | -40.85 | d20 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 57.5 | mm | 0.23 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
