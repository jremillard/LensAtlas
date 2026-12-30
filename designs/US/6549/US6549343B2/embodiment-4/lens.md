# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-4
- source: US6549343B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 94
- f_number: 1.8
- half_field_deg: 12.8
- magnification: -0.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Intermediate telephoto lens system". It has 8
elements with spherical surfaces only. The focal length is 94 mm at f/1.8, with a half field of 12.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4762.28 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.709 | 7.09 | 1.6968 / 55.5 | element 1 |
| 2 | 1072.545 | 0.2 | air |  |
| 3 | 41.111 | 11.93 | 1.5924 / 68.3 | element 2 |
| 4 | 130.062 | 4.29 | air |  |
| 5 | 407.601 | 10.37 | 1.71736 / 29.5 | element 3 |
| 6 | 24.287 | 6.64 | air |  |
| 7 | infinity | 6.31 | air | stop in the patent, stop |
| 8 | -35.407 | 2.32 | 1.58144 / 40.7 | 7 in the patent, element 4 |
| 9 | 38.907 | 7.59 | 1.72916 / 54.7 | 8 in the patent, element 5 |
| 10 | -57.457 | 0.2 | air | 9 in the patent |
| 11 | 172.273 | 4.28 | 1.7847 / 26.3 | 10 in the patent, element 6 |
| 12 | -109.229 | 1.2 | air | 11 in the patent |
| 13 | 99.307 | 2.4 | 1.61293 / 37 | 12 in the patent, element 7 |
| 14 | 45.275 | 4.07 | air | 13 in the patent |
| 15 | 59.745 | 4.99 | 1.48749 / 70.2 | 14 in the patent, element 8 |
| 16 | -7020.083 | 42.9826 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94 | mm | 0.376 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.13 | mm | 0.165 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
