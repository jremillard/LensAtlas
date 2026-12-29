# Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7

- lens: US5325233A/embodiment-4
- source: US5325233A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.6 to 5.7
- half_field_deg: 14.27 to 6.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens utilizing inner focus system". It has 12
elements with spherical surfaces only. The focal length is 82 to 196 mm at f/4.6 to 5.7, with a half
field of 14.27 to 6.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.0001 | 4.6 | 14.27 | 1.4756 | 10.6218 | 17.0111 | 23.9488 | 42.127126 |
| 2 | 135.0002 | not given | not given | 18.5672 | 11.4764 | 7.9263 | 15.0875 | 59.220632 |
| 3 | 196.0003 | 5.7 | 6.02 | 34.308 | 13.9052 | 3.0814 | 1.7628 | 74.963202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.67 | 3 | 1.5168 / 64.1 | element 1 |
| 2 | 506.941 | 0.1 | air |  |
| 3 | 52.669 | 2 | 1.80518 / 25.4 | element 2 |
| 4 | 35.719 | 5.5 | 1.5168 / 64.1 | element 3 |
| 5 | -1600.095 | d5 | air |  |
| 6 | -376.167 | 1.5 | 1.7481 / 52.3 | element 4 |
| 7 | 22.853 | 1 | air |  |
| 8 | 23.243 | 3 | 1.68893 / 31.1 | element 5 |
| 9 | 61.485 | d9 | air |  |
| 10 | -29.889 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | -170.288 | 0.5 | air |  |
| 12 | infinity | 2 | 1.80458 / 25.5 | element 7 |
| 13 | -68.957 | d13 | air |  |
| 14 | 183.64 | 3.5 | 1.56384 / 60.8 | element 8 |
| 15 | -37.143 | 0.2 | air |  |
| 16 | 56.506 | 5 | 1.6228 / 57 | element 9 |
| 17 | -25.791 | 1.7 | 1.79504 / 28.6 | element 10 |
| 18 | -180.105 | d18 | air |  |
| 19 | 75.787 | 3 | 1.69911 / 27.8 | element 11 |
| 20 | -75.959 | 1.5 | air |  |
| 21 | -76.242 | 1.5 | 1.77279 / 49.4 | element 12 |
| 22 | 26.698 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.0001 | mm | 0.328 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.1244 | mm | 0.168 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 135.0002 | mm | 0.54 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.216 | mm | 0.237 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 196.0003 | mm | 0.784 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.9569 | mm | 0.3 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
