# Zoom lens, 11 elements, 82 to 196 mm, f/4.6 to 5.7

- lens: US5325233A/embodiment-3
- source: US5325233A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.6 to 5.7
- half_field_deg: 14.59 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens utilizing inner focus system". It has 11
elements with spherical surfaces only. The focal length is 82 to 196 mm at f/4.6 to 5.7, with a half
field of 14.59 to 6.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.0001 | 4.6 | 14.59 | 1.1868 | 16.9583 | 28.3704 | 18.2528 | 42.609714 |
| 2 | 135.0002 | not given | not given | 22.3649 | 17.9175 | 14.4865 | 9.9993 | 63.787645 |
| 3 | 196.0004 | 5.7 | 6.1 | 40.0861 | 20.8296 | 2.2849 | 1.5677 | 81.509158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.408 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 41.65 | 0.5 | air |  |
| 3 | 44.449 | 5.8 | 1.5168 / 64.1 | element 2 |
| 4 | -431.934 | d4 | air |  |
| 5 | 607.826 | 1.5 | 1.7481 / 52.3 | element 3 |
| 6 | 62.671 | 1 | air |  |
| 7 | 68.968 | 2.5 | 1.79504 / 28.6 | element 4 |
| 8 | 130.884 | d8 | air |  |
| 9 | -39.957 | 1.5 | 1.79631 / 40.9 | element 5 |
| 10 | 237.119 | 2 | 1.80458 / 25.5 | element 6 |
| 11 | -88.563 | d11 | air |  |
| 12 | -550.854 | 2.5 | 1.62041 / 60.3 | element 7 |
| 13 | -38.528 | 0.2 | air |  |
| 14 | 40.001 | 4.5 | 1.6228 / 57 | element 8 |
| 15 | -32.042 | 1.3 | 1.79504 / 28.6 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | 247.854 | 2.7 | 1.7847 / 26.1 | element 10 |
| 18 | -51.977 | 1 | air |  |
| 19 | -54.064 | 1.5 | 1.77279 / 49.4 | element 11 |
| 20 | 32.155 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.0001 | mm | 0.328 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.611 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 135.0002 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.7892 | mm | 0.255 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 196.0004 | mm | 0.784 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.5104 | mm | 0.326 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
