# Zoom lens, 14 elements, 200 to 596 mm, f/9.5

- lens: US4641928A/embodiment-3
- source: US4641928A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 200 to 596
- f_number: 9.5
- half_field_deg: 6.2 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kokagu K. K. from the patent "Four-group telephoto zoom lens". It has 14
elements with spherical surfaces only. The focal length is 200 to 596 mm at f/9.5, with a half field
of 6.2 to 2.1 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 9.5 | 6.2 | 4.856 | 61.706 | 67.463 | 116.561623 |
| 2 | 596 | 9.5 | 2.1 | 126.845 | 1.044 | 6.136 | 116.563697 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 2.5 | 1.7552 / 27.64 | element 1 |
| 2 | 145.035 | 6 | 1.5168 / 64.12 | element 2 |
| 3 | 10000 | 0.1 | air |  |
| 4 | 207.952 | 5 | 1.5168 / 64.12 | element 3 |
| 5 | -1332.443 | d5 | air |  |
| 6 | -699.412 | 3 | 1.7552 / 27.64 | element 4 |
| 7 | -147 | 2 | 1.76684 / 46.76 | element 5 |
| 8 | 108.126 | 3 | air |  |
| 9 | -117.455 | 2 | 1.6968 / 55.61 | element 6 |
| 10 | 86.53 | 3 | 1.80518 / 25.36 | element 7 |
| 11 | 3180.161 | d11 | air |  |
| 12 | 270 | 4.5 | 1.6228 / 57.03 | element 8 |
| 13 | -63.608 | 1.8 | 1.7552 / 27.64 | element 9 |
| 14 | -137 | d14 | air |  |
| 15 | 84.416 | 4.5 | 1.48749 / 70.24 | element 10 |
| 16 | -218.73 | 14.3 | air |  |
| 17 | -135.948 | 2.5 | 1.80454 / 39.59 | element 11 |
| 18 | -8260 | 0.2 | air |  |
| 19 | 48.395 | 4 | 1.5168 / 64.12 | element 12 |
| 20 | 59.585 | 94.5 | air |  |
| 21 | -34.56 | 2.5 | 1.76684 / 46.76 | element 13 |
| 22 | -93.11 | 0.2 | air |  |
| 23 | 300 | 5 | 1.62588 / 35.64 | element 14 |
| 24 | -90.22 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 116.562 | mm | 0.466 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 596 | mm | 2.38 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 116.562 | mm | 0.466 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
