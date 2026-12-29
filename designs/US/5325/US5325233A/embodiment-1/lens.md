# Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7

- lens: US5325233A/embodiment-1
- source: US5325233A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.6 to 5.7
- half_field_deg: 14.49 to 6.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens utilizing inner focus system". It has 10
elements with spherical surfaces only. The focal length is 82 to 196 mm at f/4.6 to 5.7, with a half
field of 14.49 to 6.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.0001 | 4.6 | 14.49 | 1.7081 | 13.4838 | 24.1241 | 19.9208 | 44.382084 |
| 2 | 135.0002 | not given | not given | 21.0456 | 13.354 | 13.3204 | 11.5168 | 63.71456 |
| 3 | 196.0003 | 5.7 | 6.08 | 36.7911 | 17.2532 | 3.0445 | 2.1481 | 79.453561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.464 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 35.624 | 0.7 | air |  |
| 3 | 37.996 | 6 | 1.5186 / 70.1 | element 2 |
| 4 | -288.508 | d4 | air |  |
| 5 | -578.364 | 1.5 | 1.7481 / 52.3 | element 3 |
| 6 | 25.355 | 1 | air |  |
| 7 | 26.777 | 3 | 1.71736 / 29.5 | element 4 |
| 8 | 87.319 | d8 | air |  |
| 9 | -35.307 | 1.5 | 1.7481 / 52.3 | element 5 |
| 10 | -56.44 | d10 | air |  |
| 11 | infinity | 3 | 1.65844 / 50.8 | element 6 |
| 12 | -39.665 | 0.2 | air |  |
| 13 | 43.053 | 5 | 1.5186 / 70.1 | element 7 |
| 14 | -33.994 | 1.7 | 1.80518 / 25.4 | element 8 |
| 15 | -146.495 | d15 | air |  |
| 16 | 125.996 | 3.5 | 1.71736 / 29.5 | element 9 |
| 17 | -36.572 | 1 | air |  |
| 18 | -35.907 | 1.5 | 1.77279 / 49.4 | element 10 |
| 19 | 30.932 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.0001 | mm | 0.328 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.3889 | mm | 0.178 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 135.0002 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.7265 | mm | 0.255 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 196.0003 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.472 | mm | 0.318 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
