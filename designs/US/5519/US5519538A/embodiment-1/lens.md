# Zoom lens, 11 elements, 39.12 to 102 mm, f/4 to 8.2

- lens: US5519538A/embodiment-1
- source: US5519538A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.12 to 102
- f_number: 4 to 8.2
- half_field_deg: 29 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens for preventing image
from being blurred". It has 11 elements with spherical surfaces only. The focal length is 39.12 to
102 mm at f/4 to 8.2, with a half field of 29 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 |
|---|---|---|---|---|---|---|
| 1 | 39.12 | 4 | 29 | 3.5 | 13.36 | 6.455912 |
| 2 | 70 | 6.1 | 16.8 | 11 | 5.87 | 26.47582 |
| 3 | 102 | 8.2 | 11.8 | 14.51 | 2.36 | 46.64785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 47 | 0.51 | air |  |
| 3 | 43.2 | 5.47 | 1.58913 / 61.2 | element 2 |
| 4 | -43.2 | 0.1 | air |  |
| 5 | 30.75 | 3.18 | 1.58913 / 61.2 | element 3 |
| 6 | 152.239 | d6 | air |  |
| 7 | -25.97 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 21.73 | 3.09 | 1.80518 / 25.4 | element 5 |
| 9 | -86.431 | 6.07 | air |  |
| 10 | 47.859 | 6.68 | 1.51633 / 64.1 | element 6 |
| 11 | -11.97 | 1.35 | 1.80518 / 25.4 | element 7 |
| 12 | -22.263 | 0.1 | air |  |
| 13 | 213.954 | 1.9 | 1.58913 / 61.2 | element 8 |
| 14 | -36.9 | d14 | air |  |
| 15 | -102 | 3.8 | 1.80518 / 25.4 | element 9 |
| 16 | -23.205 | 1.76 | air |  |
| 17 | -24.23 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 575.504 | 3.93 | air |  |
| 19 | -15.8 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | -67.049 | 1 | air |  |
| 21 | infinity | 2 | 1.49 / 56 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.12 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.7 | mm | 0.187 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
