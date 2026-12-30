# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-1
- source: US6549343B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 94
- f_number: 1.8
- half_field_deg: 12.9
- magnification: -0.02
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

- Object at a distance of 4760.56 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 12 | -117.826 | 1.51 | air | 11 in the patent |
| 13 | 79.48 | 2.4 | 1.71736 / 29.5 | 12 in the patent, element 7 |
| 14 | 47.981 | 6.74 | air | 13 in the patent |
| 15 | 63.584 | 4.45 | 1.53172 / 48.9 | 14 in the patent, element 8 |
| 16 | 982.252 | 41.8072 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94 | mm | 0.376 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.9 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
