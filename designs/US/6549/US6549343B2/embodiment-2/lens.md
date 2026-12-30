# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-2
- source: US6549343B2
- example: Embodiment 2, in text.md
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

- Object at a distance of 4758.76 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.347 | 6.76 | 1.83481 / 42.7 | element 1 |
| 2 | 301.499 | 0.2 | air |  |
| 3 | 36.828 | 11.91 | 1.43875 / 95 | element 2 |
| 4 | 255.834 | 2.83 | air |  |
| 5 | 437.454 | 11 | 1.71736 / 29.5 | element 3 |
| 6 | 23.753 | 8.71 | air |  |
| 7 | infinity | 4.46 | air | stop in the patent, stop |
| 8 | -39.942 | 2.2 | 1.61293 / 37 | 7 in the patent, element 4 |
| 9 | 39.942 | 6.87 | 1.7859 / 44.2 | 8 in the patent, element 5 |
| 10 | -73.084 | 6.62 | air | 9 in the patent |
| 11 | 150.411 | 4.46 | 1.834 / 37.2 | 10 in the patent, element 6 |
| 12 | -150.411 | 1.2 | air | 11 in the patent |
| 13 | 43.746 | 2.4 | 1.62004 / 36.3 | 12 in the patent, element 7 |
| 14 | 37.508 | 2.96 | air | 13 in the patent |
| 15 | 99.977 | 3.41 | 1.51633 / 64.1 | 14 in the patent, element 8 |
| 16 | 577.098 | 40.8993 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94 | mm | 0.376 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
