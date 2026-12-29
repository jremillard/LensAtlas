# Camera lens, 10 elements, 100 mm, f/2.8

- lens: US4291951A/embodiment-1
- source: US4291951A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Compact type retrofocus lens". It has 10
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.49 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.84 | 17.55 | 1.55963 / 61.2 | element 1 |
| 2 | 759.17 | 0.41 | air |  |
| 3 | 167.27 | 5.71 | 1.59551 / 39.2 | element 2 |
| 4 | 46.301 | 19.59 | air |  |
| 5 | 146.85 | 9.39 | 1.60342 / 38 | element 3 |
| 6 | 239.1 | 5.31 | air |  |
| 7 | 227.26 | 3.67 | 1.691 / 54.8 | element 4 |
| 8 | 55.325 | 10.03 | air |  |
| 9 | 125.15 | 59.88 | 1.7847 / 26.2 | element 5 |
| 10 | -323.38 | 8.98 | air |  |
| 11 | 552.17 | 3.67 | 1.686 / 49.1 | element 6 |
| 12 | 124.22 | 19.83 | 1.713 / 53.9 | element 7 |
| 13 | -78.877 | 4.49 | air |  |
| 14 | -90.814 | 4.08 | 1.80518 / 25.4 | element 8 |
| 15 | 173.22 | 3.84 | air |  |
| 16 | -413.99 | 10.06 | 1.72 / 50.2 | element 9 |
| 17 | -81.051 | 0.41 | air |  |
| 18 | -542.06 | 8.62 | 1.72 / 50.2 | element 10 |
| 19 | -138.16 | 157.86389 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 157.9 | mm | 0.632 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in front of the cemented lens. The middle of the space is taken.
