# Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-8
- source: US4889416A
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Finite distance zoom lens". It has 10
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 20.32 | 2.1 | 11.4 | 1009.642 | -0.02 | 16.165 | 9.429229 |
| 2 | 30.536 | 3.2 | 11.4 | 1019.164 | -0.0303 | 0.283 | 15.81137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.398 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 23.789 | 6.298 | air |  |
| 3 | 30.171 | 2.404 | 1.80518 / 25.4 | element 2 |
| 4 | 153.854 | 0.784 | air |  |
| 5 | -83.71 | 2 | 1.744 / 44.7 | element 3 |
| 6 | 126.205 | d6 | air |  |
| 7 | 728.275 | 2 | 1.8061 / 40.9 | element 4 |
| 8 | -46.157 | 0.395 | air |  |
| 9 | 31.647 | 2.031 | 1.834 / 37.2 | element 5 |
| 10 | 82.118 | 0.2 | air |  |
| 11 | 16.752 | 5.304 | 1.7859 / 44.2 | element 6 |
| 12 | -29.718 | 1.4 | 1.84666 / 23.9 | element 7 |
| 13 | 16.103 | 6.412 | air |  |
| 14 | 30.185 | 1.81 | 1.78472 / 25.7 | element 8 |
| 15 | 12.955 | 4.425 | air |  |
| 16 | 20.482 | 5.959 | 1.834 / 37.2 | element 9 |
| 17 | -35.103 | 1.987 | air |  |
| 18 | -22.792 | 2 | 1.69895 / 30.1 | element 10 |
| 19 | -107.339 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
