# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-1
- source: US6549343B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 94
- f_number: 1.8
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Intermediate telephoto lens system". It has 8
elements with spherical surfaces only. The focal length is 94 mm at f/1.8, with a half field of 12.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d12 |
|---|---|---|---|---|---|---|
| 1 | 94 | 1.8 | 12.9 | infinity | 0 | 1.51 |
| 2 | not given | not given | not given | 4782.42 | -0.02 | 3.7 |
| 3 | not given | not given | not given | 564.547 | -0.195 | 22.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.89 | 7.17 | 1.83481 / 42.7 | element 1 |
| 2 | 359.652 | 0.2 | air |  |
| 3 | 36.877 | 10.52 | 1.497 / 81.6 | element 2 |
| 4 | 146.632 | 3.69 | air |  |
| 5 | 252.8 | 10.84 | 1.74077 / 27.8 | element 3 |
| 6 | 23.619 | 6.91 | air |  |
| 7 | infinity | 6.81 | air | stop in the patent, stop |
| 8 | -35.097 | 2.2 | 1.62588 / 35.7 | 7 in the patent, element 4 |
| 9 | 41.875 | 7.31 | 1.804 / 46.6 | 8 in the patent, element 5 |
| 10 | -60.665 | 0.2 | air | 9 in the patent |
| 11 | 191.993 | 4.12 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | -117.826 | d12 | air | 11 in the patent |
| 13 | 79.48 | 2.4 | 1.71736 / 29.5 | 12 in the patent, element 7 |
| 14 | 47.981 | 6.74 | air | 13 in the patent |
| 15 | 63.584 | 4.45 | 1.53172 / 48.9 | 14 in the patent, element 8 |
| 16 | 982.252 | 39.92 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 94 | mm | 0.376 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.92 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the space after its surface 11 for infinity, for the magnification -1/50 and for
  the shortest distance, with the magnification -0.195 and the same back focus. The object distances
  were calculated from the printed magnifications. With them the image stays within 0.1 mm of the
  printed back focus.
