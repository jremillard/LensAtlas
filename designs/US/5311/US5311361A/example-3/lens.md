# Zoom lens, 9 elements, 36.2 to 67.95 mm, f/4.6 to 5.7

- lens: US5311361A/example-3
- source: US5311361A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.95
- f_number: 4.6 to 5.7
- half_field_deg: 32.4 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit zoom lens". It has 9
elements with spherical surfaces only. The focal length is 36.2 to 67.95 mm at f/4.6 to 5.7, with a
half field of 32.4 to 17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.6 | 32.4 | 1.8 | 18.6 | 23.666388 |
| 2 | 49.58 | 5.2 | 23.5 | 7.67 | 9.92 | 26.494961 |
| 3 | 67.95 | 5.7 | 17 | 13.54 | 1.39 | 29.007652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.839 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 20.726 | 0.3 | air |  |
| 3 | 21.241 | 7.36 | 1.6425 / 58.37 | element 2 |
| 4 | 89.788 | d4 | air |  |
| 5 | 313.943 | 1.2 | 1.72916 / 54.68 | element 3 |
| 6 | 18.196 | 2.11 | air |  |
| 7 | 35.08 | 1.04 | 1.7725 / 49.66 | element 4 |
| 8 | 17.681 | 2.63 | air |  |
| 9 | 18.483 | 2.76 | 1.76182 / 26.52 | element 5 |
| 10 | 35.364 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 15.276 | 3.35 | 1.56873 / 63.16 | element 6 |
| 13 | -23.56 | 1.06 | air |  |
| 14 | -16.914 | 1 | 1.80518 / 25.43 | element 7 |
| 15 | -37.483 | 7.38 | air |  |
| 16 | -104.824 | 2.42 | 1.61484 / 51.17 | element 8 |
| 17 | -20.923 | 5.7 | air |  |
| 18 | -9.639 | 1.17 | 1.7725 / 49.66 | element 9 |
| 19 | -18.946 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.66 | mm | 0.0946 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49.58 | mm | 0.198 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.49 | mm | 0.106 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.95 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29 | mm | 0.116 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints "2ω = 32.4 ~ 23.5 ~ 17.0" for this example only. With the same focal
  lengths the other examples print these numbers as ω, so they are taken as half fields.
