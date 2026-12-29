# Zoom lens, 17 elements, 28.8 to 132 mm, f/4 to 4.6

- lens: US4890904A/example-8
- source: US4890904A
- example: Example 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 132
- f_number: 4 to 4.6
- half_field_deg: 38.6 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 17 elements with spherical surfaces only. The focal
length is 28.8 to 132 mm at f/4 to 4.6, with a half field of 38.6 to 9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 38.6 | 1 | 23.5 | 9.45 | 37.023384 |
| 2 | 60.09 | 4.4 | 19.4 | 13.5 | 11.78 | 4.93 | 58.50768 |
| 3 | 132 | 4.6 | 9 | 37.67 | 3.4 | 1 | 66.333013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.235 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 52.87 | 6.6 | air |  |
| 3 | 156.026 | 4.99 | 1.56873 / 63.2 | element 2 |
| 4 | -245.648 | 0.1 | air |  |
| 5 | 53.012 | 7.31 | 1.7725 / 49.7 | element 3 |
| 6 | -292.479 | d6 | air |  |
| 7 | 154.112 | 1.6 | 1.83481 / 42.7 | element 4 |
| 8 | 22.008 | 4.69 | air |  |
| 9 | -47.597 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 22.316 | 5.54 | 1.80518 / 25.4 | element 6 |
| 11 | -50.674 | 0.1 | air |  |
| 12 | -47.317 | 1.5 | 1.83481 / 42.7 | element 7 |
| 13 | 618.537 | d13 | air |  |
| 14 | -183.693 | 1.84 | 1.48749 / 70.1 | element 8 |
| 15 | -108.853 | 0.1 | air |  |
| 16 | 30.106 | 4.94 | 1.58921 / 41.1 | element 9 |
| 17 | -90.296 | 1.46 | air |  |
| 18 | -33.203 | 1.7 | 1.84666 / 23.9 | element 10 |
| 19 | -409.801 | 0.1 | air |  |
| 20 | 67.243 | 1.61 | 1.6968 / 55.5 | element 11 |
| 21 | 107.907 | d21 | air |  |
| 22 | 54.193 | 2.96 | 1.7725 / 49.7 | element 12 |
| 23 | 493.896 | 0.1 | air |  |
| 24 | 29.377 | 12.78 | 1.67 / 57.3 | element 13 |
| 25 | -52.949 | 0.73 | air |  |
| 26 | -66.613 | 1.7 | 1.834 / 37.2 | element 14 |
| 27 | 14.806 | 6.56 | 1.51112 / 60.5 | element 15 |
| 28 | -64.852 | 0.1 | air |  |
| 29 | 88.74 | 3.54 | 1.68893 / 31.1 | element 16 |
| 30 | -40.359 | 1.8 | air |  |
| 31 | -18.936 | 1.5 | 1.83481 / 42.7 | element 17 |
| 32 | -86.903 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.03 | mm | 0.148 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 60.09 | mm | 0.24 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.54 | mm | 0.234 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 132 | mm | 0.528 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.37 | mm | 0.265 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
