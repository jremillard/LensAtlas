# Zoom lens, 19 elements, 36 to 342 mm, f/4 to 5.6

- lens: US4896950A/example-15
- source: US4896950A
- example: Example 15, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 36 to 342 mm at f/4 to 5.6, with a
half field of 31 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 2 | 33.8 | 3.4 | 25.5 | 103.1723 |
| 2 | not given | not given | not given | 42.1 | 17.5 | 9.9 | 12.1 | 138.660379 |
| 3 | 342 | 5.6 | 3.6 | 68.9 | 1.1 | 14.3 | 3.1 | 162.226061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.48 | 3.8 | 1.72047 / 34.7 | element 1 |
| 2 | 78.92 | 13 | 1.497 / 81.6 | element 2 |
| 3 | -283.05 | 0.1 | air |  |
| 4 | 70.17 | 7.6 | 1.497 / 81.6 | element 3 |
| 5 | 292.01 | d5 | air |  |
| 6 | 98.48 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 27.88 | 7 | air |  |
| 8 | -76.03 | 3 | 1.84666 / 23.9 | element 5 |
| 9 | -55.86 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 60.72 | 1.2 | air |  |
| 11 | 42.45 | 6.7 | 1.84666 / 23.9 | element 7 |
| 12 | -42.45 | 1.4 | air |  |
| 13 | -32.62 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 229.43 | d14 | air |  |
| 15 | infinity | 3.41 | air | stop |
| 16 | 110.64 | 4 | 1.697 / 48.5 | element 9 |
| 17 | -163.7 | 0.1 | air |  |
| 18 | 57.75 | 4 | 1.66672 / 48.3 | element 10 |
| 19 | 309.28 | 0.1 | air |  |
| 20 | 615.63 | 5 | 1.6228 / 57 | element 11 |
| 21 | -58.51 | 2.3 | 1.84666 / 23.9 | element 12 |
| 22 | -1009.91 | d22 | air |  |
| 23 | -184.04 | 4 | 1.84666 / 23.9 | element 13 |
| 24 | -39.89 | 1.5 | 1.883 / 40.8 | element 14 |
| 25 | 82.83 | d25 | air |  |
| 26 | -747.16 | 9 | 1.62374 / 47.1 | element 15 |
| 27 | -29.42 | 2.4 | 1.883 / 40.8 | element 16 |
| 28 | -70.61 | 0.1 | air |  |
| 29 | 451.12 | 7 | 1.53256 / 45.9 | element 17 |
| 30 | -63.51 | 0.1 | air |  |
| 31 | 173.21 | 2 | 1.84666 / 23.9 | element 18 |
| 32 | 46.78 | 8 | 1.697 / 48.5 | element 19 |
| 33 | -254.08 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 342 | mm | 1.7 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for position 2.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
