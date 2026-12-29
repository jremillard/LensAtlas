# Camera lens, 5 elements, 1.21 to 1.48 mm, f/6.8 to 9.7

- lens: US6252723B1/embodiment-12
- source: US6252723B1
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.21 to 1.48
- f_number: 6.8 to 9.7
- half_field_deg: 74.8 to 43.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 5
elements with spherical surfaces only. The focal length is 1.21 to 1.48 mm at f/6.8 to 9.7, with a
half field of 74.8 to 43.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

| position | focal length | F-number | half field (deg) | object distance | d7 | d9 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1.21 | 6.8 | 74.8 | 12 | 0.1 | 1.40581 | 0.039658 |
| 2 | 1.48 | 9.7 | 43.15 | 1.9 | 1.35581 | 0.15 | 0.088882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.78 | element 1 |
| 2 | 0.7403 | 0.4194 | air |  |
| 3 | infinity | 0.2 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | 2.1275 | 1.7387 | 1.68893 / 31.07 | element 2 |
| 6 | -1.3323 | 0.05 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 282.6298 | 0.2 | 1.84666 / 23.78 | element 3 |
| 9 | 2.6319 | d9 | air |  |
| 10 | 4.5636 | 0.8674 | 1.883 / 40.76 | element 4 |
| 11 | -1.756 | 0.2 | 1.84666 / 23.78 | element 5 |
| 12 | -4.2149 | 0.1 | air |  |
| 13 | infinity | 0.62 | 1.514 / 75 |  |
| 14 | infinity | 1.212 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.21 | mm | 0.006 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 1.48 | mm | 0.006 | printed | lens table of Embodiment 12 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 74.8 deg | 1.1 | mm | 0.022000000000000002 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an image height of 1.1 mm for both positions.
- At position 2 a ray tracer gives an image height of 1.25 mm for the printed field, not 1.1 mm. The
  number for this position is therefore not in the table of expected results.
