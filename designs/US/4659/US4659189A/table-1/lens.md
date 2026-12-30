# Zoom lens, 15 elements, 100 to 300 mm, f/5.6

- lens: US4659189A/table-1
- source: US4659189A
- example: Table 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- half_field_deg: 12.2 to 4.125
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of reduced total length". It has
15 elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6, with a half
field of 12.2 to 4.125 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.2 | 4.8981 | 38.3929 | 26.6852 | 73.171755 |
| 2 | 200 | 5.6 | not given | 46.2258 | 19.2287 | 4.5217 | 73.173139 |
| 3 | 300 | 5.6 | 4.125 | 59.9983 | 0.0678 | 9.9101 | 73.175781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.417 | 2.95 | 1.7495 / 35.3 | element 1 |
| 2 | 67.277 | 7.86 | 1.48749 / 70.1 | element 2 |
| 3 | 1859.198 | 0.2 | air |  |
| 4 | 86.296 | 6.88 | 1.43387 / 95.1 | element 3 |
| 5 | -475.658 | d5 | air |  |
| 6 | -178.429 | 1.47 | 1.6968 / 55.5 | element 4 |
| 7 | 59.454 | 2.78 | air |  |
| 8 | -78.609 | 1.47 | 1.6968 / 55.5 | element 5 |
| 9 | 41.786 | 3.54 | 1.84666 / 23.9 | element 6 |
| 10 | 233.772 | d10 | air |  |
| 11 | 126.853 | 5.6 | 1.53375 / 55.5 | element 7 |
| 12 | -34.309 | 2.36 | 1.80518 / 25.4 | element 8 |
| 13 | -61.011 | d13 | air |  |
| 14 | 22.517 | 6.39 | 1.54739 / 53.6 | element 9 |
| 15 | -309.651 | 1.47 | 1.7725 / 49.6 | element 10 |
| 16 | 74.975 | 1.08 | air |  |
| 17 | 32.59 | 2.46 | 1.834 / 37.2 | element 11 |
| 18 | 14.974 | 6.39 | 1.60311 / 60.7 | element 12 |
| 19 | 47.289 | 13.57 | air |  |
| 20 | 188.208 | 2.46 | 1.56732 / 42.8 | element 13 |
| 21 | -50.767 | 1.31 | air |  |
| 22 | -19.742 | 1.47 | 1.7725 / 49.6 | element 14 |
| 23 | 28.735 | 4.42 | 1.5927 / 35.3 | element 15 |
| 24 | -52.809 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
