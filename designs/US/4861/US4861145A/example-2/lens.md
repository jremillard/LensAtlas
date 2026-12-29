# Zoom lens, 15 elements, 36 to 131 mm, f/4.6 to 5.6

- lens: US4861145A/example-2
- source: US4861145A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.6
- half_field_deg: 32.5 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small-size zoom lens of widely variable
magnification". It has 15 elements with spherical surfaces only. The focal length is 36 to 131 mm at
f/4.6 to 5.6, with a half field of 32.5 to 9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 32.5 | 0.851 | 22.16 | 5.596 | 8.661 | 33.404055 |
| 2 | 68.673 | not given | not given | 15.648 | 11.911 | 2.973 | 16.076 | 36.74977 |
| 3 | 131 | 5.6 | 9 | 30.339 | 2.688 | 3.612 | 18.855 | 37.04099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.973 | 1.32 | 1.80518 / 25.5 | element 1 |
| 2 | 62.658 | 6.16 | 1.58913 / 61.3 | element 2 |
| 3 | -201.201 | 0.2 | air |  |
| 4 | 39.959 | 4 | 1.58913 / 61.3 | element 3 |
| 5 | 100.434 | d5 | air |  |
| 6 | 49.003 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 14.628 | 5.5 | air |  |
| 8 | -75.848 | 1.1 | 1.755 / 52.3 | element 5 |
| 9 | 106.88 | 0.2 | air |  |
| 10 | 21.192 | 3.5 | 1.5927 / 35.5 | element 6 |
| 11 | -79.297 | 1 | air |  |
| 12 | -31.606 | 1.1 | 1.7725 / 49.6 | element 7 |
| 13 | 24.9 | 2.5 | 1.76182 / 26.6 | element 8 |
| 14 | 118.848 | d14 | air |  |
| 15 | 51.373 | 1.96 | 1.6968 / 55.5 | element 9 |
| 16 | -195.181 | 0.21 | air |  |
| 17 | 19.697 | 3.04 | 1.6968 / 55.5 | element 10 |
| 18 | 96.517 | 1.4 | air |  |
| 19 | -40.183 | 3.9 | 1.6727 / 32.2 | element 11 |
| 20 | 24.709 | 1.2 | air |  |
| 21 | 109.058 | 4.4 | 1.5168 / 64.2 | element 12 |
| 22 | -23.67 | d22 | air |  |
| 23 | 40.892 | 4.99 | 1.54072 / 47.2 | element 13 |
| 24 | -22.137 | 2 | air |  |
| 25 | -18.975 | 1.53 | 1.834 / 37.3 | element 14 |
| 26 | -79.874 | d26 | air |  |
| 27 | -24.495 | 2.49 | 1.6968 / 55.5 | element 15 |
| 28 | -37.451 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.403 | mm | 0.134 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 68.673 | mm | 0.275 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.749 | mm | 0.147 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.04 | mm | 0.148 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
