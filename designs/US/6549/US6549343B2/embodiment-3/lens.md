# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-3
- source: US6549343B2
- example: Embodiment 3, in text.md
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

- Object at a distance of 4765.88 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.363 | 9.63 | 1.804 / 46.6 | element 1 |
| 2 | 519.203 | 0.2 | air |  |
| 3 | 38.341 | 10.15 | 1.56907 / 71.3 | element 2 |
| 4 | 114.782 | 3.46 | air |  |
| 5 | 255.536 | 10.45 | 1.74077 / 27.8 | element 3 |
| 6 | 24.117 | 6.94 | air |  |
| 7 | infinity | 6.46 | air | stop in the patent, stop |
| 8 | -39.95 | 2.2 | 1.62588 / 35.7 | 7 in the patent, element 4 |
| 9 | 40.808 | 7.05 | 1.8044 / 39.6 | 8 in the patent, element 5 |
| 10 | -63.414 | 0.2 | air | 9 in the patent |
| 11 | 199.812 | 3.93 | 1.7495 / 35.3 | 10 in the patent, element 6 |
| 12 | -121.757 | 1.21 | air | 11 in the patent |
| 13 | 163.412 | 2.4 | 1.71736 / 29.5 | 12 in the patent, element 7 |
| 14 | 50.058 | 4.05 | air | 13 in the patent |
| 15 | 58.774 | 7.14 | 1.62004 / 36.3 | 14 in the patent, element 8 |
| 16 | -1556.108 | 41.3938 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94 | mm | 0.376 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.55 | mm | 0.158 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
