# Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6

- lens: US4662724A/example-1
- source: US4662724A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.4 to 209.7
- f_number: 3.5 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 60.4 to 209.7 mm at f/3.5 to 4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.31 behind surface 22, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 60.4 | 3.5 | not given | 1.2 | 25.03 | 3.01 | 35.330125 |
| 2 | 112.6 | 4.1 | not given | 25.11 | 14.44 | 1.64 | 47.285455 |
| 3 | 209.7 | 4.6 | not given | 43.21 | 0.75 | 6.28 | 56.330956 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.169 | 1.47 | 1.7495 / 35.2 | element 1 |
| 2 | 59.886 | 7.33 | 1.48749 / 70.2 | element 2 |
| 3 | -531.005 | 0.17 | air |  |
| 4 | 72.905 | 6.9 | 1.48749 / 70.2 | element 3 |
| 5 | -311.442 | d5 | air |  |
| 6 | -199.936 | 1.99 | 1.75692 / 31.7 | element 4 |
| 7 | -80.887 | 0.78 | 1.80218 / 44.7 | element 5 |
| 8 | 38.41 | 4.92 | air |  |
| 9 | -29.996 | 0.78 | 1.58913 / 61.2 | element 6 |
| 10 | 60.669 | 3.45 | 1.90837 / 23.2 | element 7 |
| 11 | -194.902 | d11 | air |  |
| 12 | 133.654 | 3.28 | 1.53172 / 49.1 | element 8 |
| 13 | -90.72 | 0.17 | air |  |
| 14 | 75.016 | 5.87 | 1.4645 / 65.8 | element 9 |
| 15 | -39.498 | 1.29 | 1.79504 / 28.6 | element 10 |
| 16 | -141.145 | d16 | air |  |
| 17 | 47.598 | 4.31 | 1.6172 / 54 | element 11 |
| 18 | -211.249 | 3.37 | air |  |
| 19 | -322.764 | 2.76 | 1.4645 / 65.8 | element 12 |
| 20 | -61.686 | 1.21 | air |  |
| 21 | -61.922 | 1.38 | 1.80518 / 25.4 | element 13 |
| 22 | -212.617 | 39.86 | air |  |
| 23 | -19.636 | 1.99 | 1.713 / 54 | element 14 |
| 24 | -35.614 | 0.09 | air |  |
| 25 | 134.054 | 2.42 | 1.64831 / 33.8 | element 15 |
| 26 | -178.821 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.4 | mm | 0.242 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.35 | mm | 0.141 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 112.6 | mm | 0.45 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.3 | mm | 0.189 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 209.7 | mm | 0.839 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.36 | mm | 0.225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
