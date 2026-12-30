# Zoom lens, 17 elements, 36.03 to 196.04 mm, f/3.5 to 4.5

- lens: US4789229A/embodiment-3
- source: US4789229A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.03 to 196.04
- f_number: 3.5 to 4.5
- half_field_deg: 31 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 36.03 to 196.04 mm at f/3.5 to 4.5, with a half field
of 31 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.03 | 3.5 | 31 | 1.867 | 27.372 | 13.504 | 1.622 | 41.454358 |
| 2 | 85.83 | not given | not given | 31.345 | 14.948 | 8.013 | 19.595 | 41.444018 |
| 3 | 196.04 | 4.5 | 6.3 | 49.843 | 2.741 | 6.066 | 33.04 | 41.594263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.2511 | 2.29 | 1.80518 / 25.43 | element 1 |
| 2 | 78.5728 | 7.98 | 1.618 / 63.38 | element 2 |
| 3 | -221.4068 | 0.2 | air |  |
| 4 | 61.6679 | 4.86 | 1.72 / 46.03 | element 3 |
| 5 | 165.8793 | d5 | air |  |
| 6 | 131.4563 | 1.42 | 1.804 / 46.57 | element 4 |
| 7 | 19.3079 | 5.0216 | air |  |
| 8 | -48.9816 | 1.39 | 1.788 / 47.38 | element 5 |
| 9 | 97.3482 | 0.1905 | air |  |
| 10 | 36.9123 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -63.4051 | 1.7 | air |  |
| 12 | -33.2626 | 1.39 | 1.7725 / 49.66 | element 7 |
| 13 | 933.4244 | d13 | air |  |
| 14 | infinity | 0.9524 | air | stop |
| 15 | 65.4971 | 4.98 | 1.60729 / 59.38 | element 8 |
| 16 | -52.3558 | 0.19 | air |  |
| 17 | 67.4426 | 5.8 | 1.51742 / 52.41 | element 9 |
| 18 | -33.7413 | 1.4 | 1.7552 / 27.51 | element 10 |
| 19 | -2224.3729 | 1.4146 | air |  |
| 20 | 31.5731 | 4.95 | 1.53172 / 48.9 | element 11 |
| 21 | 148.5652 | 8.7098 | air |  |
| 22 | -94.8911 | 1.57 | 1.8061 / 40.95 | element 12 |
| 23 | 46.4585 | d23 | air |  |
| 24 | -1836.2174 | 3.75 | 1.51454 / 54.69 | element 13 |
| 25 | -42.0029 | 0.2 | air |  |
| 26 | 78.329 | 7.3 | 1.51742 / 52.41 | element 14 |
| 27 | -27.3994 | 1.2365 | air |  |
| 28 | -24.7529 | 1.46 | 1.834 / 37.16 | element 15 |
| 29 | -65.7735 | d29 | air |  |
| 30 | 313.3376 | 3.6 | 1.5927 / 35.29 | element 16 |
| 31 | -97.1419 | 0.135 | air |  |
| 32 | -80.2502 | 2.45 | 1.7859 / 44.18 | element 17 |
| 33 | -625.9883 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.03 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 85.83 | mm | 0.343 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 196.04 | mm | 0.784 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 11 is printed as 63.4051 and taken as -63.4051. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
