# Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-4
- source: US4889416A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.32 to 30.536
- f_number: 2.1 to 3.2
- half_field_deg: 11.4
- magnification: -0.02 to -0.0303
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Finite distance zoom lens". It has 11
elements with spherical surfaces only. The focal length is 20.32 to 30.536 mm at f/2.1 to 3.2, with
a half field of 11.4 degrees. It is used at a magnification of -0.02 to -0.0303. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.32 | 2.1 | 11.4 | 1007.691 | -0.02 | 19.474 | 14.87961 |
| 2 | 30.536 | 3.2 | 11.4 | 1017.22 | -0.0303 | 3.592 | 21.26263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.144 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 17.58 | 4.861 | air |  |
| 3 | 20.895 | 2.165 | 1.84666 / 23.9 | element 2 |
| 4 | 46.475 | 1.126 | air |  |
| 5 | -114.97 | 2.3 | 1.7725 / 49.6 | element 3 |
| 6 | 77.571 | d6 | air |  |
| 7 | 417.998 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 37.7 | 2.894 | 1.7725 / 49.6 | element 5 |
| 9 | -65.139 | 0.525 | air |  |
| 10 | 34.108 | 2.128 | 1.834 / 37.2 | element 6 |
| 11 | 80.389 | 0.2 | air |  |
| 12 | 16.021 | 5.408 | 1.804 / 46.6 | element 7 |
| 13 | 91.61 | 1.701 | air |  |
| 14 | 227.605 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 19.064 | 2.687 | air |  |
| 16 | 26.175 | 1.4 | 1.7552 / 27.5 | element 9 |
| 17 | 11.092 | 3.554 | air |  |
| 18 | 19.235 | 3.013 | 1.8061 / 40.9 | element 10 |
| 19 | -56.231 | 0.879 | air |  |
| 20 | -17.885 | 2 | 1.62004 / 36.3 | element 11 |
| 21 | -27.619 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
