# Zoom lens, 12 elements, 72 to 145.1 mm, f/4.5

- lens: US4232942A/example-2
- source: US4232942A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 145.1
- f_number: 4.5
- half_field_deg: 16.7 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optically compensated zoom lens". It has 12
elements with spherical surfaces only. The focal length is 72 to 145.1 mm at f/4.5, with a half
field of 16.7 to 8.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.5 | 16.7 | 3.383 | 29.114 | 5.4 | 82.803868 |
| 2 | 108 | 4.5 | not given | 18.938 | 13.559 | 20.955 | 82.764676 |
| 3 | 145.1 | 4.5 | 8.5 | 29.968 | 2.529 | 31.985 | 82.74359 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.85 | 2.5 | 1.7552 / 27.5 | element 1 |
| 2 | 45.873 | 9.1 | 1.66672 / 48.3 | element 2 |
| 3 | -841.936 | d3 | air |  |
| 4 | -162.312 | 1.35 | 1.60311 / 60.7 | element 3 |
| 5 | 57.573 | 2.44 | air |  |
| 6 | -62.644 | 1.35 | 1.60311 / 60.7 | element 4 |
| 7 | 51.763 | 3.5 | 1.7552 / 27.5 | element 5 |
| 8 | -2739.5 | d8 | air |  |
| 9 | 1057.55 | 3.47 | 1.60311 / 60.7 | element 6 |
| 10 | -56.3805 | 0.15 | air |  |
| 11 | 75.392 | 4.39 | 1.60311 / 60.7 | element 7 |
| 12 | -57 | 1.4 | 1.7552 / 27.5 | element 8 |
| 13 | -3578.3 | d13 | air |  |
| 14 | -45.952 | 1.2 | 1.53996 / 59.5 | element 9 |
| 15 | 1540.6 | 0.15 | air |  |
| 16 | 37.454 | 3.31 | 1.66755 / 41.9 | element 10 |
| 17 | -297.024 | 5.74 | air |  |
| 18 | -109.144 | 1.1 | 1.6398 / 34.5 | element 11 |
| 19 | 33.671 | 6.61 | air |  |
| 20 | 239.68 | 3.23 | 1.6935 / 53.2 | element 12 |
| 21 | -46.332 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 108 | mm | 0.432 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 145.1 | mm | 0.58 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
