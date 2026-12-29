# Zoom lens, 15 elements, 35.999 to 102 mm

- lens: US5191476A/embodiment-5
- source: US5191476A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.999 to 102
- f_number: not given
- half_field_deg: 2.44
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 15
elements with spherical surfaces only. The focal length is 35.999 to 102 mm, with a half field of
2.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9992 | not given | 2.44 | 2.3114 | 19.3842 | 14.2317 | 42.961505 |
| 2 | 59.9998 | not given | not given | 17.35 | 12.8622 | 8.3758 | 51.868241 |
| 3 | 101.9999 | not given | not given | 30.7561 | 6.7919 | 5.3811 | 57.838484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.449 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 74.499 | 10 | 1.5168 / 64.1 | element 2 |
| 3 | -259.546 | 0.1 | air |  |
| 4 | 46.543 | 8.5 | 1.56384 / 60.7 | element 3 |
| 5 | 145.855 | d5 | air |  |
| 6 | 325.539 | 2 | 1.6968 / 55.6 | element 4 |
| 7 | 21.769 | 4.7 | air |  |
| 8 | 86.499 | 3.3 | 1.6727 / 32.2 | element 5 |
| 9 | 159.011 | 1.8 | air |  |
| 10 | -55.728 | 1.8 | 1.84042 / 43.3 | element 6 |
| 11 | 42.756 | 1 | air |  |
| 12 | 34.832 | 8 | 1.73038 / 25.5 | element 7 |
| 13 | -17.01 | 1.8 | 1.90265 / 35.7 | element 8 |
| 14 | 1289.022 | d14 | air |  |
| 15 | 150.079 | 4 | 1.4645 / 65.8 | element 9 |
| 16 | -121.431 | 0.2 | air |  |
| 17 | 45.18 | 12 | 1.51823 / 58.9 | element 10 |
| 18 | -26.375 | 2 | 1.86074 / 23 | element 11 |
| 19 | -62.148 | d19 | air |  |
| 20 | 44.264 | 7.5 | 1.79631 / 40.9 | element 12 |
| 21 | -82.574 | 0.1 | air |  |
| 22 | 35.948 | 3.8 | 1.56384 / 60.7 | element 13 |
| 23 | 94.333 | 3.3 | air |  |
| 24 | -53.118 | 2 | 1.80384 / 33.9 | element 14 |
| 25 | 28.578 | 4 | air |  |
| 26 | -202.206 | 4.5 | 1.51823 / 58.9 | element 15 |
| 27 | -42.134 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9992 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.9632 | mm | 0.172 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 59.9998 | mm | 0.24 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.8707 | mm | 0.207 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.9999 | mm | 0.408 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.842 | mm | 0.231 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
