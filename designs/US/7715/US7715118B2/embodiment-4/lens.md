# Camera lens, 9 elements, 34.43 mm, f/2.88

- lens: US7715118B2/embodiment-4
- source: US7715118B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.43
- f_number: 2.88
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 34.43 mm at f/2.88, with a half field of 23.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 6.207 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 34.43 | 2.88 | 23.4 | infinity | 0 | 1 | 37.007525 |
| 2 | not given | not given | not given | 64.7 | -0.5 | 13.31 | 37.007123 |
| 3 | not given | not given | not given | 30.23 | -1 | 25.63 | 37.009228 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.104 | 2.9 | 1.80518 / 25.4 | element 1 |
| 2 | 46.173 | 0.26 | air |  |
| 3 | 26.891 | 1.6 | 1.744 / 44.8 | element 2 |
| 4 | 11.58 | 13.56 | air |  |
| 5 | 45.822 | 5.27 | 1.7725 / 49.6 | element 3 |
| 6 | -14.791 | 1.3 | 1.54814 / 45.8 | element 4 |
| 7 | 295.333 | 8.33 | air |  |
| 8 | -25.168 | 1.2 | 1.74077 / 27.8 | element 5 |
| 9 | 52.842 | 1.43 | air |  |
| 10 | -61.557 | 2.82 | 1.6516 / 58.5 | element 6 |
| 11 | -20.881 | 0.21 | air |  |
| 12 | 51.98 | 3.35 | 1.741 / 52.7 | element 7 |
| 13 | -37.779 | d13 | air |  |
| 14 | 232.315 | 1.39 | 1.7725 / 49.6 | element 8 |
| 15 | 34.13 | 0.72 | air |  |
| 16 | 53.207 | 2.58 | 1.54814 / 45.8 | element 9 |
| 17 | -122.135 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.43 | mm | 0.138 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
