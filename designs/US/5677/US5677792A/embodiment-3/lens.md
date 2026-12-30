# Zoom lens, 15 elements, 1 to 11.51 mm, f/1.65 to 2.77

- lens: US5677792A/embodiment-3
- source: US5677792A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 11.51
- f_number: 1.65 to 2.77
- half_field_deg: 29.25 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zooming optical system". It has 15 elements
with spherical surfaces only. The focal length is 1 to 11.51 mm at f/1.65 to 2.77, with a half field
of 29.25 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 385 from surface 1.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 | d19 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.25 | 0.16 | 3 | 1.17 | 1.332964 |
| 2 | 4.05 | not given | not given | 2.54 | 0.48 | 1.31 | 1.331537 |
| 3 | 11.51 | 2.77 | 2.8 | 3.33 | 0.7 | 0.29 | 1.347589 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7375 | 0.2626 | 1.60311 / 60.7 | element 1 |
| 2 | 12.2336 | 0.7002 | air |  |
| 3 | infinity | 0.2101 | 1.523 / 58.6 |  |
| 4 | infinity | 0.5777 | 1.4165 / 52.2 |  |
| 5 | infinity | 0.2101 | 1.523 / 58.6 |  |
| 6 | infinity | 0.1751 | air |  |
| 7 | 7.7081 | 0.2451 | 1.84666 / 23.8 | element 2 |
| 8 | 3.9667 | 1.1028 | 1.60311 / 60.7 | element 3 |
| 9 | -19.8893 | 0.035 | air |  |
| 10 | 3.7864 | 0.6127 | 1.7725 / 49.6 | element 4 |
| 11 | 10.5603 | d11 | air |  |
| 12 | 8.0018 | 0.1225 | 1.7725 / 49.6 | element 5 |
| 13 | 1.1709 | 0.5094 | air |  |
| 14 | -5.315 | 0.105 | 1.713 / 53.8 | element 6 |
| 15 | 1.9159 | 0.1663 | air |  |
| 16 | 2.0181 | 0.3501 | 1.84666 / 23.8 | element 7 |
| 17 | 13.0216 | d17 | air |  |
| 18 | -2.4853 | 0.14 | 1.713 / 53.8 | element 8 |
| 19 | -32.276 | d19 | air |  |
| 20 | infinity | 0.3501 | air | stop |
| 21 | 10.0139 | 0.5252 | 1.51823 / 59 | element 9 |
| 22 | -3.4547 | 0.0263 | air |  |
| 23 | 4.9535 | 0.4726 | 1.60311 / 60.7 | element 10 |
| 24 | -11.3311 | 0.0263 | air |  |
| 25 | 3.804 | 0.3676 | 1.51633 / 64.2 | element 11 |
| 26 | 24.4906 | 0.1838 | air |  |
| 27 | -5.1796 | 0.14 | 1.80518 / 25.4 | element 12 |
| 28 | 10.8253 | 1.14 | air |  |
| 29 | 3.5539 | 0.4201 | 1.51633 / 64.2 | element 13 |
| 30 | -10.1088 | 0.0263 | air |  |
| 31 | 1.8311 | 0.1751 | 1.84666 / 23.8 | element 14 |
| 32 | 1.4193 | 0.1663 | air |  |
| 33 | 2.5917 | 0.3676 | 1.48749 / 70.2 | element 15 |
| 34 | 6.8372 | 0.8753 | air |  |
| 35 | infinity | 0.8753 | 1.51633 / 64.2 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.05 | mm | 0.0162 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11.51 | mm | 0.046 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the distance to the object is 385 at all focal lengths. With it the image
  stays in its place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
