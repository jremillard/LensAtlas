# Camera lens, 9 elements, 30.9 mm, f/2.88

- lens: US7715118B2/embodiment-5
- source: US7715118B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.9
- f_number: 2.88
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 30.9 mm at f/2.88, with a half field of 25.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 2.499 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 30.9 | 2.88 | 25.9 | infinity | 0 | 1 | 37.002837 |
| 2 | not given | not given | not given | 55.48 | -0.5 | 11.48 | 37.003433 |
| 3 | not given | not given | not given | 24.55 | -1 | 21.97 | 37.00434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.394 | 3.25 | 1.80518 / 25.4 | element 1 |
| 2 | 91.208 | 0.1 | air |  |
| 3 | 35.023 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 12.842 | 17.28 | air |  |
| 5 | 29.44 | 4.63 | 1.7725 / 49.6 | element 3 |
| 6 | -19.024 | 1.4 | 1.53172 / 48.9 | element 4 |
| 7 | 80 | 5.33 | air |  |
| 8 | -21.776 | 1.72 | 1.72825 / 28.5 | element 5 |
| 9 | 38.951 | 1.21 | air |  |
| 10 | -229.975 | 2.95 | 1.6968 / 55.5 | element 6 |
| 11 | -21.674 | 0.3 | air |  |
| 12 | 49.762 | 2.91 | 1.7725 / 49.6 | element 7 |
| 13 | -46.233 | d13 | air |  |
| 14 | -146.584 | 1.5 | 1.8044 / 39.6 | element 8 |
| 15 | 39.339 | 0.98 | air |  |
| 16 | 72.376 | 3.25 | 1.58144 / 40.7 | element 9 |
| 17 | -45.032 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
