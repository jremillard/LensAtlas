# Camera lens, 9 elements, 30.9 mm, f/2.88

- lens: US7715118B2/embodiment-2
- source: US7715118B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.9
- f_number: 2.88
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 30.9 mm at f/2.88, with a half field of 26 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 5.448 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 30.9 | 2.88 | 26 | infinity | 0 | 1 | 37.01065 |
| 2 | not given | not given | not given | 56.2 | -0.5 | 12.32 | 37.011496 |
| 3 | not given | not given | not given | 25.29 | -1 | 23.64 | 37.007836 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.912 | 2.74 | 1.80518 / 25.4 | element 1 |
| 2 | 59.633 | 0.26 | air |  |
| 3 | 30.134 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 11.406 | 12.63 | air |  |
| 5 | 42.9 | 5.49 | 1.72 / 50.2 | element 3 |
| 6 | -13.9 | 1.3 | 1.53172 / 48.9 | element 4 |
| 7 | 1020.662 | 9.35 | air |  |
| 8 | -28.995 | 1.27 | 1.80518 / 25.4 | element 5 |
| 9 | 52.842 | 1.26 | air |  |
| 10 | -80.026 | 2.96 | 1.6968 / 55.5 | element 6 |
| 11 | -22.49 | 0.2 | air |  |
| 12 | 50.63 | 3.36 | 1.7725 / 49.6 | element 7 |
| 13 | -37.78 | d13 | air |  |
| 14 | 156 | 1.2 | 1.72 / 50.2 | element 8 |
| 15 | 32.2 | 0.77 | air |  |
| 16 | 51 | 2.5 | 1.53172 / 48.9 | element 9 |
| 17 | -170.4 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
