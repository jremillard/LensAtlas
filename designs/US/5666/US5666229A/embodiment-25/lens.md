# Zoom lens, 11 elements, 38.834 to 110.514 mm, f/4 to 8.1

- lens: US5666229A/embodiment-25
- source: US5666229A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.834 to 110.514
- f_number: 4 to 8.1
- half_field_deg: 28.7 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 38.834 to 110.514 mm at f/4 to 8.1, with
a half field of 28.7 to 10.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8342 | 4 | 28.7 | 2.1349 | 3.5163 | 2.7628 | 13.3197 | 9.382414 |
| 2 | 74.848 | 6.2 | 15.6 | 12.3653 | 1.9043 | 4.3748 | 5.347 | 30.8309 |
| 3 | 110.5144 | 8.1 | 10.8 | 17.5814 | 1.0046 | 5.2744 | 1.6326 | 49.9782 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.798 | 3.767 | 1.5186 / 69.98 | element 1 |
| 2 | -44.5884 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -78.7295 | d3 | air |  |
| 4 | -54.9069 | 1.256 | 1.713 / 53.93 | element 3 |
| 5 | 24.4992 | 1.005 | air |  |
| 6 | 17.9303 | 2.261 | 1.7552 / 27.61 | element 4 |
| 7 | 96.514 | 1.256 | air |  |
| 8 | -18.9385 | 1.256 | 1.7481 / 52.3 | element 5 |
| 9 | -146.9549 | d9 | air |  |
| 10 | 353.864 | 1.884 | 1.62041 / 60.14 | element 6 |
| 11 | -21.7044 | d11 | air |  |
| 12 | infinity | 1.884 | air | stop |
| 13 | 24.8823 | 3.265 | 1.53996 / 59.6 | element 7 |
| 14 | -12.7472 | 1.256 | 1.80518 / 25.35 | element 8 |
| 15 | -30.4725 | d15 | air |  |
| 16 | -40.9609 | 3.14 | 1.80518 / 25.35 | element 9 |
| 17 | -18.6 | 1.407 | air |  |
| 18 | -24.1455 | 1.256 | 1.84042 / 43.35 | element 10 |
| 19 | -45.4651 | 3.365 | air |  |
| 20 | -13.2802 | 1.507 | 1.77279 / 49.45 | element 11 |
| 21 | -78.332 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8342 | mm | 0.155 | printed | lens table of Embodiment 25 in text.md |
| f_2 | focal length | position 2 | 74.848 | mm | 0.299 | printed | lens table of Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 110.5144 | mm | 0.442 | printed | lens table of Embodiment 25 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.386 | mm | 0.0375 | printed | lens table of Embodiment 25 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.8407 | mm | 0.123 | printed | lens table of Embodiment 25 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.996 | mm | 0.2 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
