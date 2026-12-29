# Zoom lens, 10 elements, 100 to 191 mm, f/3.5

- lens: US4169660A/embodiment-3
- source: US4169660A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 191
- f_number: 3.5
- half_field_deg: 31 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 100 to 191 mm at f/3.5, with a half field of 31 to
17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 92.86 | 121.259275 |
| 2 | 137.4 | 3.5 | not given | 40.81 | 147.101441 |
| 3 | 191 | 3.5 | 17 | 1.8 | 184.105043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.693 | 22.8 | 1.60323 / 42.5 | element 1 |
| 2 | -2879.172 | 1.9 | air |  |
| 3 | 2776.004 | 4.2 | 1.6779 / 55.5 | element 2 |
| 4 | 66.347 | 18.9 | air |  |
| 5 | 496.166 | 4.2 | 1.713 / 53.9 | element 3 |
| 6 | 118.458 | 15.8 | air |  |
| 7 | 94.69 | 10.8 | 1.59507 / 35.6 | element 4 |
| 8 | 227.424 | d8 | air |  |
| 9 | 202.204 | 9.7 | 1.62041 / 60.3 | element 5 |
| 10 | -202.204 | 2.8 | 1.80518 / 25.5 | element 6 |
| 11 | -400.225 | 0.3 | air |  |
| 12 | 73.964 | 13.6 | 1.51118 / 50.9 | element 7 |
| 13 | 682.897 | 0.3 | air |  |
| 14 | 57.583 | 12.5 | 1.5168 / 64.2 | element 8 |
| 15 | 77.7 | 10.8 | air |  |
| 16 | -1029.49 | 4.2 | 1.80518 / 25.5 | element 9 |
| 17 | 51.911 | 14.4 | air |  |
| 18 | 179.496 | 10.5 | 1.64831 / 33.8 | element 10 |
| 19 | -108.731 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 121.28 | mm | 0.485 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 137.4 | mm | 0.55 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 147.1 | mm | 0.588 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 191 | mm | 0.764 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 184.08 | mm | 0.736 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
