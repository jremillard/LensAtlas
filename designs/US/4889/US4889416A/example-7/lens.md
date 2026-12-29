# Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-7
- source: US4889416A
- example: Example 7, in text.md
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
| 1 | 20.32 | 2.1 | 11.4 | 1002.726 | -0.02 | 18.061 | 9.944316 |
| 2 | 30.536 | 3.2 | 11.4 | 1012.213 | -0.0303 | 2.179 | 16.32578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.318 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 22.505 | 12.034 | air |  |
| 3 | 21.453 | 3.662 | 1.78472 / 25.7 | element 2 |
| 4 | 70.06 | 0.741 | air |  |
| 5 | -232.134 | 2 | 1.834 / 37.2 | element 3 |
| 6 | 30.666 | d6 | air |  |
| 7 | 580.397 | 2 | 1.8061 / 40.9 | element 4 |
| 8 | -46.329 | 0.389 | air |  |
| 9 | 30.806 | 1.708 | 1.834 / 37.2 | element 5 |
| 10 | 78.051 | 0.2 | air |  |
| 11 | 16.583 | 5.353 | 1.7859 / 44.2 | element 6 |
| 12 | -29.458 | 1.4 | 1.84666 / 23.9 | element 7 |
| 13 | 15.949 | 5.88 | air |  |
| 14 | 32.531 | 1.81 | 1.7552 / 27.5 | element 8 |
| 15 | 12.142 | 4.184 | air |  |
| 16 | 20.246 | 5.832 | 1.834 / 37.2 | element 9 |
| 17 | -46.848 | 2.353 | air |  |
| 18 | -63.241 | 2 | 1.76182 / 26.6 | element 10 |
| 19 | 439.647 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
