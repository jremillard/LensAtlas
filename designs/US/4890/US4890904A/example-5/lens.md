# Zoom lens, 17 elements, 28.67 to 132 mm, f/4 to 4.6

- lens: US4890904A/example-5
- source: US4890904A
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.67 to 132
- f_number: 4 to 4.6
- half_field_deg: 38.7 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 17 elements with spherical surfaces only. The focal
length is 28.67 to 132 mm at f/4 to 4.6, with a half field of 38.7 to 9 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.67 | 4 | 38.7 | 1 | 20.71 | 11 | 36.981378 |
| 2 | 60.28 | 4.4 | 19.3 | 13.5 | 10 | 5.7 | 59.547378 |
| 3 | 132 | 4.6 | 9 | 36.52 | 3 | 1 | 70.535615 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 607.957 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 56.671 | 6 | air |  |
| 3 | 124.681 | 5.21 | 1.58913 / 61 | element 2 |
| 4 | -290.13 | 0.1 | air |  |
| 5 | 55.374 | 6.96 | 1.7725 / 49.7 | element 3 |
| 6 | -374.17 | d6 | air |  |
| 7 | 147.629 | 1.6 | 1.83481 / 42.7 | element 4 |
| 8 | 21.699 | 4.64 | air |  |
| 9 | -50.941 | 1.5 | 1.713 / 53.8 | element 5 |
| 10 | 20.748 | 5.83 | 1.80518 / 25.4 | element 6 |
| 11 | -50.802 | 1.5 | 1.83481 / 42.7 | element 7 |
| 12 | 179.202 | d12 | air |  |
| 13 | 52.911 | 4.59 | 1.64769 / 33.8 | element 8 |
| 14 | -46.149 | 1.15 | air |  |
| 15 | -27.218 | 1.7 | 1.84666 / 23.9 | element 9 |
| 16 | -172.838 | 0.1 | air |  |
| 17 | 43.086 | 2.72 | 1.6968 / 55.5 | element 10 |
| 18 | 119.162 | d18 | air |  |
| 19 | 57.461 | 3.34 | 1.7725 / 49.7 | element 11 |
| 20 | -709.936 | 0.1 | air |  |
| 21 | 37.097 | 8.48 | 1.6935 / 53.2 | element 12 |
| 22 | -38.522 | 2 | 1.71736 / 29.5 | element 13 |
| 23 | -2463.768 | 4.06 | air |  |
| 24 | 242.418 | 1.7 | 1.834 / 37.2 | element 14 |
| 25 | 15.161 | 6.47 | 1.51454 / 54.7 | element 15 |
| 26 | -99.092 | 0.1 | air |  |
| 27 | 123.491 | 3.5 | 1.68893 / 31.1 | element 16 |
| 28 | -35.052 | 1.33 | air |  |
| 29 | -20.432 | 1.5 | 1.83481 / 42.7 | element 17 |
| 30 | -88.612 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.67 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.98 | mm | 0.148 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 60.28 | mm | 0.241 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.53 | mm | 0.238 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 132 | mm | 0.528 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.5 | mm | 0.282 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
