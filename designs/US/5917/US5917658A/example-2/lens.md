# Zoom lens, 17 elements, 80.5 to 196.6 mm, f/2.85

- lens: US5917658A/example-2
- source: US5917658A
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.5 to 196.6
- f_number: 2.85
- half_field_deg: 15.45 to 6.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 80.5 to 196.6 mm at f/2.85, with a half field of 15.45
to 6.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d19 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 80.5 | 2.85 | 15.45 | 4.028 | 13.674 | 29.021 | 14.02 | 41.38516 |
| 2 | 124.8 | 2.85 | 9.83 | 28.511 | 9.068 | 19.031 | 4.13 | 41.392823 |
| 3 | 196.6 | 2.85 | 6.19 | 45.481 | 8.25 | 2.22 | 4.781 | 41.397935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.8722 | 2.65 | 1.74077 / 27.79 | element 1 |
| 2 | 79.8317 | 12.19 | 1.497 / 81.61 | element 2 |
| 3 | -441.2787 | 0.15 | air |  |
| 4 | 107.9894 | 7.07 | 1.43875 / 94.97 | element 3 |
| 5 | 980.0111 | d5 | air |  |
| 6 | -418.3135 | 1.85 | 1.72 / 50.25 | element 4 |
| 7 | 115.9507 | 0.827 | air |  |
| 8 | 158.1502 | 1.85 | 1.70154 / 41.24 | element 5 |
| 9 | 41.7474 | 8.642 | 1.84666 / 23.78 | element 6 |
| 10 | -175.7302 | 0.1 | air |  |
| 11 | -505.6635 | 1.65 | 1.83481 / 42.72 | element 7 |
| 12 | 60.4107 | d12 | air |  |
| 13 | -57.649 | 1.85 | 1.8044 / 39.58 | element 8 |
| 14 | 739.805 | d14 | air |  |
| 15 | -2528.9515 | 3.68 | 1.7725 / 49.6 | element 9 |
| 16 | -116.1073 | 0.12 | air |  |
| 17 | 89.9955 | 8 | 1.497 / 81.61 | element 10 |
| 18 | -55.9794 | 1.85 | 1.80518 / 25.43 | element 11 |
| 19 | -200.8718 | d19 | air |  |
| 20 | infinity | 1.58 | air | stop |
| 21 | 58.7259 | 8.045 | 1.7725 / 49.6 | element 12 |
| 22 | 377.6569 | 18.852 | air |  |
| 23 | -579.0489 | 4.459 | 1.6668 / 33.04 | element 13 |
| 24 | 38.5508 | 0.12 | air |  |
| 25 | 28.4188 | 4.08 | 1.48749 / 70.21 | element 14 |
| 26 | 58.6745 | 10.678 | air |  |
| 27 | 67.7937 | 3.761 | 1.80518 / 25.43 | element 15 |
| 28 | -1826.1372 | 18.098 | air |  |
| 29 | -23.2205 | 1.65 | 1.63636 / 35.37 | element 16 |
| 30 | -61.6604 | 0.12 | air |  |
| 31 | 100.4474 | 3.855 | 1.8044 / 39.58 | element 17 |
| 32 | -317.4629 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.5 | mm | 0.322 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 124.8 | mm | 0.499 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 196.6 | mm | 0.786 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
