# Camera lens, 9 elements, 34.15 mm, f/2.88

- lens: US7715118B2/embodiment-6
- source: US7715118B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.15
- f_number: 2.88
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 34.15 mm at f/2.88, with a half field of 23.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 6.211 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 34.15 | 2.88 | 23.6 | infinity | 0 | 1 | 38.507501 |
| 2 | not given | not given | not given | 63.5 | -0.5 | 12.56 | 38.506657 |
| 3 | not given | not given | not given | 29.43 | -1 | 24.1 | 38.504012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.624 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 51.745 | 0.2 | air |  |
| 3 | 26.745 | 1.64 | 1.7859 / 44.2 | element 2 |
| 4 | 11.186 | 12.09 | air |  |
| 5 | 41.624 | 5.91 | 1.7725 / 49.6 | element 3 |
| 6 | -14.298 | 1.3 | 1.54814 / 45.8 | element 4 |
| 7 | 74.774 | 8.82 | air |  |
| 8 | -24.755 | 1.2 | 1.7226 / 28.1 | element 5 |
| 9 | 63.11 | 0.91 | air |  |
| 10 | -78.86 | 3.11 | 1.61999 / 60.3 | element 6 |
| 11 | -18.95 | 0.2 | air |  |
| 12 | 45.226 | 3.27 | 1.741 / 52.7 | element 7 |
| 13 | -45.226 | d13 | air |  |
| 14 | -270.253 | 1.2 | 1.7725 / 49.6 | element 8 |
| 15 | 38.311 | 0.5 | air |  |
| 16 | 60.87 | 2.85 | 1.54814 / 45.8 | element 9 |
| 17 | -60.87 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.15 | mm | 0.137 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
