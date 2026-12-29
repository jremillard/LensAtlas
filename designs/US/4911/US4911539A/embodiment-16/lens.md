# Zoom lens, 10 elements, 36.041 to 78.007 mm, f/3.6 to 7.7

- lens: US4911539A/embodiment-16
- source: US4911539A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.041 to 78.007
- f_number: 3.6 to 7.7
- half_field_deg: 30.35 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.041 to 78.007 mm at f/3.6 to 7.7, with a half field
of 30.35 to 15.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 36.0407 | 3.6 | 30.35 | 10.1835 | 9.954477 |
| 2 | 53.9645 | not given | not given | 4.7135 | 27.8357 |
| 3 | 78.0071 | 7.7 | 15.55 | 1.3235 | 51.82068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.483 | 2.95 | 1.53172 / 49.1 | element 1 |
| 2 | 119.495 | 1.3 | air |  |
| 3 | -40 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 33.159 | 1.6 | air |  |
| 5 | -13.902 | 2 | 1.62588 / 35.6 | element 3 |
| 6 | -25.047 | 0.2 | air |  |
| 7 | 111.061 | 3 | 1.7495 / 35.2 | element 4 |
| 8 | -28.93 | 0.2 | air |  |
| 9 | 34.537 | 4 | 1.51454 / 54.6 | element 5 |
| 10 | -10.252 | 1 | 1.86074 / 23 | element 6 |
| 11 | -17.055 | 2.18 | air |  |
| 12 | -116.105 | 1.2 | 1.7552 / 27.6 | element 7 |
| 13 | -51.124 | d13 | air |  |
| 14 | -36.708 | 2.7 | 1.80458 / 25.5 | element 8 |
| 15 | -14.692 | 1.66 | air |  |
| 16 | -12.526 | 1.2 | 1.834 / 37.3 | element 9 |
| 17 | -49.501 | 2.1 | air |  |
| 18 | -17.095 | 1.3 | 1.834 / 37.3 | element 10 |
| 19 | -39.836 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0407 | mm | 0.144 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 53.9645 | mm | 0.216 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 78.0071 | mm | 0.312 | printed | lens table of Embodiment 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.9546 | mm | 0.0398 | printed | lens table of Embodiment 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.8364 | mm | 0.111 | printed | lens table of Embodiment 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.8227 | mm | 0.207 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
