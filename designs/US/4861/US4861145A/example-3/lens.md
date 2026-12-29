# Zoom lens, 14 elements, 36 to 131 mm, f/4.58 to 5.63

- lens: US4861145A/example-3
- source: US4861145A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.58 to 5.63
- half_field_deg: 32.6 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small-size zoom lens of widely variable
magnification". It has 14 elements with spherical surfaces only. The focal length is 36 to 131 mm at
f/4.58 to 5.63, with a half field of 32.6 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.58 | 32.6 | 1.097 | 22.412 | 5.438 | 8.905 | 32.795308 |
| 2 | 68.673 | not given | not given | 14.969 | 11.579 | 2.24 | 17.549 | 35.62438 |
| 3 | 131 | 5.63 | 9.1 | 29.714 | 2.538 | 1.083 | 19.774 | 37.882353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.311 | 1.32 | 1.84666 / 23.8 | element 1 |
| 2 | 61.973 | 6.16 | 1.62299 / 58.1 | element 2 |
| 3 | -222.055 | 0.2 | air |  |
| 4 | 37.155 | 4 | 1.62041 / 60.3 | element 3 |
| 5 | 69.283 | d5 | air |  |
| 6 | 66.906 | 1.32 | 1.755 / 52.3 | element 4 |
| 7 | 14.857 | 6 | air |  |
| 8 | -43.768 | 1.22 | 1.64 / 60.2 | element 5 |
| 9 | 203.394 | 0.1 | air |  |
| 10 | 21.662 | 6 | 1.5927 / 35.5 | element 6 |
| 11 | -17.542 | 1 | 1.72916 / 54.7 | element 7 |
| 12 | 59.207 | d12 | air |  |
| 13 | 52.349 | 2.45 | 1.6968 / 55.5 | element 8 |
| 14 | -213.731 | 0.21 | air |  |
| 15 | 18.574 | 3.33 | 1.64 / 60.2 | element 9 |
| 16 | 87.93 | 1.4 | air |  |
| 17 | -42.002 | 3.68 | 1.6727 / 32.2 | element 10 |
| 18 | 27.167 | 1.2 | air |  |
| 19 | 98.708 | 4.57 | 1.5168 / 64.2 | element 11 |
| 20 | -25.829 | d20 | air |  |
| 21 | 37.758 | 5 | 1.54072 / 47.2 | element 12 |
| 22 | -23.442 | 2 | air |  |
| 23 | -18.51 | 1.5 | 1.834 / 37.3 | element 13 |
| 24 | -71.031 | d24 | air |  |
| 25 | -19.923 | 2.49 | 1.8042 / 46.5 | element 14 |
| 26 | -27.124 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.793 | mm | 0.131 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 68.673 | mm | 0.275 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.621 | mm | 0.142 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.878 | mm | 0.152 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
