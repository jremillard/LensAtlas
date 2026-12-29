# Zoom lens, 13 elements, 38.789 to 134.303 mm, f/4.1 to 9

- lens: US5666229A/embodiment-31
- source: US5666229A
- example: Embodiment 31, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.789 to 134.303
- f_number: 4.1 to 9
- half_field_deg: 31.1 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements with spherical surfaces only. The focal length is 38.789 to 134.303 mm at f/4.1 to 9, with
a half field of 31.1 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7886 | 4.1 | 31.1 | 2.2273 | 10.8513 | 3.7674 | 7.5349 | 15.11744 |
| 2 | 75.4066 | 6.2 | 15.6 | 8.041 | 4.6265 | 6.5729 | 4.7295 | 33.50728 |
| 3 | 134.3033 | 9 | 8.9 | 14.2816 | 1.2558 | 8.7907 | 2.5116 | 59.85549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.6549 | 1.38 | 1.86074 / 23.01 | element 1 |
| 2 | 39.2015 | 4.4 | 1.5186 / 69.98 | element 2 |
| 3 | -62.7175 | d3 | air |  |
| 4 | -45.903 | 1.26 | 1.713 / 53.93 | element 3 |
| 5 | 19.5941 | 3.27 | 1.80458 / 25.5 | element 4 |
| 6 | 178.9901 | 1.51 | air |  |
| 7 | -22.5805 | 1.26 | 1.79668 / 45.37 | element 5 |
| 8 | -73.6686 | d8 | air |  |
| 9 | 79.3709 | 1.88 | 1.58913 / 61.09 | element 6 |
| 10 | -67.2061 | 0.13 | air |  |
| 11 | 20.4984 | 2.51 | 1.58913 / 61.09 | element 7 |
| 12 | -49.3638 | 1.26 | 1.80384 / 33.89 | element 8 |
| 13 | -153.4973 | d13 | air |  |
| 14 | infinity | 1.88 | air | stop |
| 15 | 34.0595 | 2.51 | 1.51835 / 60.23 | element 9 |
| 16 | -18.5751 | 1.26 | 1.80518 / 25.35 | element 10 |
| 17 | -76.0016 | d17 | air |  |
| 18 | -67.5899 | 2.89 | 1.80518 / 25.35 | element 11 |
| 19 | -16.301 | 1.26 | 1.84042 / 45.35 | element 12 |
| 20 | -92.0923 | 4.63 | air |  |
| 21 | -11.0898 | 1.51 | 1.77279 / 49.95 | element 13 |
| 22 | -22.1015 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7886 | mm | 0.155 | printed | lens table of Embodiment 31 in text.md |
| f_2 | focal length | position 2 | 75.4066 | mm | 0.302 | printed | lens table of Embodiment 31 in text.md |
| f_3 | focal length | position 3 | 134.3033 | mm | 0.537 | printed | lens table of Embodiment 31 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.1356 | mm | 0.0605 | printed | lens table of Embodiment 31 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.5467 | mm | 0.134 | printed | lens table of Embodiment 31 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.9424 | mm | 0.24 | printed | lens table of Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
