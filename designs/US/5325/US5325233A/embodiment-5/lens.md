# Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7

- lens: US5325233A/embodiment-5
- source: US5325233A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.6 to 5.7
- half_field_deg: 14.51 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens utilizing inner focus system". It has 12
elements with spherical surfaces only. The focal length is 82 to 196 mm at f/4.6 to 5.7, with a half
field of 14.51 to 6.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.0001 | 4.6 | 14.51 | 1.8446 | 14.4711 | 25.4004 | 23.3187 | 40.317169 |
| 2 | 135.0003 | not given | not given | 22.7861 | 15.4045 | 13.1401 | 13.7042 | 61.258191 |
| 3 | 196.0004 | 5.7 | 6.09 | 40.5469 | 18.2995 | 2.9565 | 3.2318 | 79.019556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.429 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 59.382 | 4 | 1.5168 / 64.1 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 93.865 | 3.4 | 1.5168 / 64.1 | element 3 |
| 5 | 628.285 | d5 | air |  |
| 6 | 421.322 | 1.5 | 1.7481 / 52.3 | element 4 |
| 7 | 48.901 | 1 | air |  |
| 8 | 46.635 | 2.5 | 1.79504 / 28.6 | element 5 |
| 9 | 77.187 | d9 | air |  |
| 10 | -35.631 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 233.897 | 2 | 1.80458 / 25.5 | element 7 |
| 12 | -73.806 | d12 | air |  |
| 13 | -635.118 | 2.5 | 1.62041 / 60.3 | element 8 |
| 14 | -37.954 | 0.2 | air |  |
| 15 | 48.573 | 4.5 | 1.6228 / 57 | element 9 |
| 16 | -30.436 | 1.3 | 1.79504 / 28.6 | element 10 |
| 17 | -406.476 | d17 | air |  |
| 18 | 185.445 | 2.7 | 1.7847 / 26.1 | element 11 |
| 19 | -65.898 | 1 | air |  |
| 20 | -73.338 | 1.5 | 1.77279 / 49.4 | element 12 |
| 21 | 32.627 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.0001 | mm | 0.328 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.3196 | mm | 0.161 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 135.0003 | mm | 0.54 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.2611 | mm | 0.245 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 196.0004 | mm | 0.784 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.022 | mm | 0.316 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
