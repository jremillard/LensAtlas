# Zoom lens, 8 elements, 36 to 68 mm, f/4.78 to 7

- lens: US5339195A/example-1
- source: US5339195A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.78 to 7
- half_field_deg: 30.96 to 17.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two unit zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/4.78 to 7, with a half
field of 30.96 to 17.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 4.78 | 30.96 | 22.093 | 25.009407 |
| 2 | 49.5 | 5.72 | 23.57 | 11.605 | 32.637691 |
| 3 | 68 | 7 | 17.62 | 3.996 | 43.091384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.548 | 1.5 | 1.7725 / 49.66 | element 1 |
| 2 | 19.43 | 4.74 | air |  |
| 3 | 22.868 | 3 | 1.78472 / 25.68 | element 2 |
| 4 | 37.88 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 43.097 | 2.82 | 1.48749 / 70.2 | element 3 |
| 7 | -21.905 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | -32.902 | 0.2 | air |  |
| 9 | 12.276 | 3.56 | 1.51633 / 64.15 | element 5 |
| 10 | -129.692 | 1.58 | air |  |
| 11 | -33.207 | 1.75 | 1.834 / 37.16 | element 6 |
| 12 | 22.511 | 3.01 | air |  |
| 13 | 54.595 | 4.67 | 1.61293 / 37 | element 7 |
| 14 | -18.841 | 7.6 | air |  |
| 15 | -9.526 | 1.5 | 1.7725 / 49.66 | element 8 |
| 16 | -23.224 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.01 | mm | 0.1 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.64 | mm | 0.131 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.09 | mm | 0.172 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
