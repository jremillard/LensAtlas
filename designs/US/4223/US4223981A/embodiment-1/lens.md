# Zoom lens, 12 elements, 80 to 200 mm, f/4.5

- lens: US4223981A/embodiment-1
- source: US4223981A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 80 to 200 mm at f/4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 4.5 | not given | 3.229 | 32.195 | 19.006 | 42.411727 |
| 2 | 126.5 | 4.5 | not given | 28.213 | 20.247 | 5.97 | 42.339518 |
| 3 | 200 | 4.5 | not given | 44.014 | 1.355 | 9.06 | 42.172969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.893 | 4.5 | 1.56384 / 60.8 | element 1 |
| 2 | -428.12 | 0.1 | air |  |
| 3 | 166.732 | 7.3 | 1.60311 / 60.7 | element 2 |
| 4 | -128.331 | 2 | 1.80518 / 25.5 | element 3 |
| 5 | -1348.93 | d5 | air |  |
| 6 | -280 | 3.4 | 1.7552 / 27.5 | element 4 |
| 7 | -39 | 0.9 | 1.5168 / 64.2 | element 5 |
| 8 | 52.182 | 4.1 | air |  |
| 9 | -39.47 | 1.1 | 1.58913 / 61.2 | element 6 |
| 10 | 126.118 | d10 | air |  |
| 11 | 171.444 | 4.15 | 1.62041 / 60.3 | element 7 |
| 12 | -33.125 | 0.9 | 1.7552 / 27.5 | element 8 |
| 13 | -67.765 | d13 | air |  |
| 14 | 38.04 | 5.3 | 1.5168 / 64.2 | element 9 |
| 15 | 795.392 | 1 | air |  |
| 16 | -151.741 | 2 | 1.75692 / 31.7 | element 10 |
| 17 | -582 | 55.8 | air |  |
| 18 | -23.129 | 2.4 | 1.713 / 53.9 | element 11 |
| 19 | -39.626 | 0.2 | air |  |
| 20 | 68.585 | 5.3 | 1.51823 / 59 | element 12 |
| 21 | -138.19 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 126.5 | mm | 0.506 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 1 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.495 | mm | 0.17 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.495 | mm | 0.17 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
