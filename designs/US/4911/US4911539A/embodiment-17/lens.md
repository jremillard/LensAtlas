# Zoom lens, 10 elements, 35.784 to 78.221 mm, f/3.5 to 7.6

- lens: US4911539A/embodiment-17
- source: US4911539A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.784 to 78.221
- f_number: 3.5 to 7.6
- half_field_deg: 30.5 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 35.784 to 78.221 mm at f/3.5 to 7.6, with a half field
of 30.5 to 15.5 degrees. The table gives 3 positions.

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
| 1 | 35.784 | 3.5 | 30.5 | 8.6687 | 9.31009 |
| 2 | 54.9856 | not given | not given | 3.6287 | 27.30747 |
| 3 | 78.2206 | 7.6 | 15.5 | 0.8387 | 49.08519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.527 | 2.95 | 1.5168 / 64.1 | element 1 |
| 2 | 283.195 | 1.3 | air |  |
| 3 | -50 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 28.531 | 1.6 | air |  |
| 5 | -13.141 | 2 | 1.62588 / 35.6 | element 3 |
| 6 | -21.216 | 0.2 | air |  |
| 7 | 350.054 | 3 | 1.7495 / 35.2 | element 4 |
| 8 | -37.132 | 0.2 | air |  |
| 9 | 35.426 | 4 | 1.54814 / 45.9 | element 5 |
| 10 | -9.725 | 1 | 1.86074 / 23 | element 6 |
| 11 | -16.307 | 1.71 | air |  |
| 12 | infinity | 1 | 1.86074 / 23 | element 7 |
| 13 | -86.074 | d13 | air |  |
| 14 | -22.991 | 2.44 | 1.78472 / 25.8 | element 8 |
| 15 | -15.257 | 3.37 | air |  |
| 16 | -12.788 | 1.08 | 1.834 / 37.3 | element 9 |
| 17 | -42.069 | 1.9 | air |  |
| 18 | -17 | 1.18 | 1.834 / 37.3 | element 10 |
| 19 | -30.154 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.784 | mm | 0.143 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 54.9856 | mm | 0.22 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 78.2206 | mm | 0.313 | printed | lens table of Embodiment 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3092 | mm | 0.0372 | printed | lens table of Embodiment 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.3038 | mm | 0.109 | printed | lens table of Embodiment 17 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.0786 | mm | 0.196 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
