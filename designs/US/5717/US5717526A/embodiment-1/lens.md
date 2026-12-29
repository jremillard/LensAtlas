# Zoom lens, 11 elements, 38.62 to 121.24 mm, f/4.6 to 9

- lens: US5717526A/embodiment-1
- source: US5717526A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.62 to 121.24
- f_number: 4.6 to 9
- half_field_deg: 29.73 to 9.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 38.62 to 121.24 mm at f/4.6 to 9, with a
half field of 29.73 to 9.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.62 | 4.6 | 29.73 | 2.125 | 1.2473 | 5.2555 | 2.4973 | 17.7619 | 9.3744 |
| 2 | 75 | 7 | 15.635 | 12.0454 | 2.4433 | 2.8634 | 3.6933 | 10.8985 | 27.72606 |
| 3 | 121.24 | 9 | 9.825 | 20.473 | 3.25 | 1.25 | 4.5 | 6.1892 | 45.550196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.3855 | 4.25 | 1.5186 / 69.98 | element 1 |
| 2 | -46.6249 | 1.25 | 1.86074 / 23.01 | element 2 |
| 3 | -85.259 | d3 | air |  |
| 4 | -27.499 | 1.125 | 1.835 / 42.97 | element 3 |
| 5 | 19.5991 | 0.875 | air |  |
| 6 | 17.8894 | 2.875 | 1.7552 / 27.53 | element 4 |
| 7 | -37.2913 | d7 | air |  |
| 8 | -22.9462 | 1.125 | 1.8042 / 46.51 | element 5 |
| 9 | 194.2802 | d9 | air |  |
| 10 | 210.6413 | 2.125 | 1.5168 / 64.1 | element 6 |
| 11 | -20.105 | d11 | air |  |
| 12 | infinity | 2.25 | air | stop |
| 13 | 22.2701 | 3.75 | 1.5186 / 69.98 | element 7 |
| 14 | -14.3176 | 1.125 | 1.80458 / 25.5 | element 8 |
| 15 | -35.2967 | d15 | air |  |
| 16 | -924.4876 | 3.375 | 1.86074 / 23.01 | element 9 |
| 17 | -26.8317 | 0.129 | air |  |
| 18 | -55.9965 | 1.25 | 1.835 / 42.97 | element 10 |
| 19 | 134.1184 | 4.759 | air |  |
| 20 | -13.5637 | 1.375 | 1.835 / 42.97 | element 11 |
| 21 | -73.8073 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.62 | mm | 0.154 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3746 | mm | 0.0375 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.7261 | mm | 0.111 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 121.24 | mm | 0.485 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.5503 | mm | 0.182 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
