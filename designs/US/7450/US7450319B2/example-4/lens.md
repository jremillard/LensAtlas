# Zoom lens, 12 elements, 40.8 to 147.9 mm, f/4.1 to 5.8

- lens: US7450319B2/example-4
- source: US7450319B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 147.9
- f_number: 4.1 to 5.8
- half_field_deg: 15.2 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 40.8 to 147.9 mm at f/4.1 to 5.8, with a half field of 15.2 to
4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 40.8 | 4.1 | 15.2 | 4.95 | 12.97 | 13.7 | 29.92 |
| 2 | 77.5 | 4.8 | 8.2 | 41.7 | 4.86 | 10.54 | 36.76 |
| 3 | 147.9 | 5.8 | 4.3 | 56.43 | 1.61 | 1.5 | 54.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.974 | 3.42 | 1.6031 / 60.6 | element 1 |
| 2 | -221.186 | 0.45 | air |  |
| 3 | -363.38 | 1.8 | 1.8052 / 25.4 | element 2 |
| 4 | 314.708 | d4 | air |  |
| 5 | 105.397 | 1.41 | 1.6712 / 57.6 | element 3 |
| 6 | 26.011 | 3.92 | air |  |
| 7 | 30.744 | 0.98 | 1.5315 / 66.2 | element 4 |
| 8 | 16.748 | 2.82 | 1.6869 / 30.2 | element 5 |
| 9 | 54.583 | 1.48 | air |  |
| 10 | -38.745 | 1.06 | 1.7725 / 49.6 | element 6 |
| 11 | 136.36 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 84.87 | 2.33 | 1.4875 / 70.2 | element 7 |
| 14 | -47.027 | 0.15 | air |  |
| 15 | 23.439 | 4.17 | 1.497 / 81.5 | element 8 |
| 16 | -30.846 | 1.14 | 1.9167 / 25.4 | element 9 |
| 17 | -204.81 | 10.66 | air |  |
| 18 | 167.137 | 2.53 | 1.8628 / 21.9 | element 10 |
| 19 | -37.473 | 0.28 | air |  |
| 20 | 26.074 | 2.4 | 1.6988 / 48.9 | element 11 |
| 21 | 110.272 | 1.73 | air |  |
| 22 | -35.799 | 0.96 | 1.9037 / 31.3 | element 12 |
| 23 | 23.352 | d23 | air |  |
| 24 | infinity | 4.63 | 1.5163 / 64.1 |  |
| 25 | infinity | 2.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.327 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 147.9 | mm | 0.592 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table gives 41.04 mm at position 1, 0.6 % more than printed.
