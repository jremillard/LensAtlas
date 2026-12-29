# Zoom lens, 8 elements, 143.7 to 134.6 mm, f/10.9 to 10.3

- lens: US5731911A/embodiment-6
- source: US5731911A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 143.7 to 134.6
- f_number: 10.9 to 10.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 143.7 to 134.6 mm at f/10.9 to 10.3. The table gives 2
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 143.7 | 10.9 | not given | 2 | 9.22 | 45.9 | -19.142987 |
| 2 | 134.6 | 10.3 | not given | 7.5 | 9.09 | 40.53 | -16.003108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.02 | 3.5 | 1.6057 / 37.8 | element 1 |
| 2 | -121.48 | 2.2 | 1.85 / 40 | element 2 |
| 3 | 22.62 | 1.2 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 21.26 | 6.8 | 1.5176 / 53.5 | element 3 |
| 6 | -23.94 | 2.5 | 1.8467 / 23.8 | element 4 |
| 7 | -51.83 | d7 | air |  |
| 8 | 37.67 | 4.5 | 1.5927 / 35.5 | element 5 |
| 9 | -26.23 | 0.9 | air |  |
| 10 | -21.07 | 3.62 | 1.85 / 40 | element 6 |
| 11 | 48.66 | 22 | air |  |
| 12 | -17.08 | 2.6 | 1.7725 / 49.8 | element 7 |
| 13 | -67.38 | 4.6 | air |  |
| 14 | 711.51 | 6.87 | 1.6734 / 29.3 | element 8 |
| 15 | -47.56 | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 143.7 | mm | 0.575 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 134.6 | mm | 0.538 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
