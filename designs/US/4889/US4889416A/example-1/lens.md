# Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2

- lens: US4889416A/example-1
- source: US4889416A
- example: Example 1, in text.md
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
| 1 | 20.32 | 2.1 | 11.4 | 1007.776 | -0.02 | 18.598 | 14.47977 |
| 2 | 30.536 | 3.2 | 11.4 | 1017.336 | -0.0303 | 2.715 | 20.86336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.288 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 17.468 | 4.77 | air |  |
| 3 | 20.742 | 2.212 | 1.84666 / 23.9 | element 2 |
| 4 | 45.455 | 1.072 | air |  |
| 5 | -138.775 | 2.3 | 1.7725 / 49.6 | element 3 |
| 6 | 74.049 | d6 | air |  |
| 7 | 392.213 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 41.627 | 2.809 | 1.7725 / 49.6 | element 5 |
| 9 | -61.018 | 0.378 | air |  |
| 10 | 33.924 | 2.076 | 1.834 / 37.2 | element 6 |
| 11 | 81.323 | 0.2 | air |  |
| 12 | 16.03 | 5.92 | 1.804 / 46.6 | element 7 |
| 13 | 88.193 | 1.723 | air |  |
| 14 | 448.73 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 15.006 | 2.785 | air |  |
| 16 | 24.956 | 1.4 | 1.7552 / 27.5 | element 9 |
| 17 | 12.276 | 2.92 | air |  |
| 18 | 19.344 | 4.545 | 1.8061 / 40.9 | element 10 |
| 19 | -36.73 | 0.66 | air |  |
| 20 | -18.714 | 2 | 1.62004 / 36.3 | element 11 |
| 21 | -32.553 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 30.536 | mm | 0.122 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 50 and 33, from the film to the screen, and no object
  distance. The table starts at the screen, so the magnifications here are -1/50 and -1/33. The
  object distance and the last thickness are calculated from them.
