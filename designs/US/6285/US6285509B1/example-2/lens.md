# Zoom projection lens, 12 elements, 100 to 158.97 mm, f/2.3 to 3

- lens: US6285509B1/example-2
- source: US6285509B1
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 158.97
- f_number: 2.3 to 3
- half_field_deg: 25.25 to 16.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus
having the same". It has 12 elements with spherical surfaces only. The focal length is 100 to 158.97
mm at f/2.3 to 3, with a half field of 25.25 to 16.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.3 | 25.25 | 39.86 | 27.3 | 39.54 | 2.76 | 38.222274 |
| 2 | 130.63 | not given | not given | 15.98 | 41.55 | 28.81 | 23.12 | 38.224008 |
| 3 | 158.97 | 3 | 16.15 | 3.17 | 53.99 | 13.83 | 38.48 | 38.216276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.961 | 12.42 | 1.60311 / 60.6 | element 1 |
| 2 | -411.372 | 0.55 | air |  |
| 3 | 205.115 | 4.42 | 1.51633 / 64.1 | element 2 |
| 4 | 58.412 | 26.29 | air |  |
| 5 | -76.525 | 4.14 | 1.51633 / 64.1 | element 3 |
| 6 | 273.991 | 1.38 | air |  |
| 7 | 144.155 | 7.18 | 1.80518 / 25.4 | element 4 |
| 8 | 477.185 | d8 | air |  |
| 9 | 238.906 | 7.45 | 1.834 / 37.2 | element 5 |
| 10 | -238.906 | 0.41 | air |  |
| 11 | 236.764 | 16.01 | 1.72 / 50.2 | element 6 |
| 12 | -56.537 | 3.31 | 1.76182 / 26.5 | element 7 |
| 13 | -373.8 | d13 | air | stop |
| 14 | -112.532 | 3.31 | 1.48749 / 70.2 | element 8 |
| 15 | 112.532 | d15 | air |  |
| 16 | -189.788 | 17.94 | 1.6968 / 55.5 | element 9 |
| 17 | -59.517 | 2.76 | air |  |
| 18 | -58.018 | 4.97 | 1.80518 / 25.4 | element 10 |
| 19 | -105.595 | 1.38 | air |  |
| 20 | -1913.013 | 11.04 | 1.63854 / 55.4 | element 11 |
| 21 | -201.683 | d21 | air |  |
| 22 | 205.826 | 15.46 | 1.63854 / 55.4 | element 12 |
| 23 | -385.215 | 9.66 | air |  |
| 24 | infinity | 82.82 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 130.63 | mm | 0.523 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 158.97 | mm | 0.636 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
