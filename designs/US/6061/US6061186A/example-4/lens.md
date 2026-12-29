# Zoom lens, 19 elements, 28.71 to 266.69 mm, f/4.22 to 5.81

- lens: US6061186A/example-4
- source: US6061186A
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.71 to 266.69
- f_number: 4.22 to 5.81
- half_field_deg: 37 to 4.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 28.71 to 266.69 mm at f/4.22 to 5.81, with a half field of 37 to
4.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d29 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.71 | 4.22 | 37 | 1 | 29.94 | 18.95 | 1.09 | 41.825562 |
| 2 | 88.86 | not given | not given | 37.75 | 13.58 | 10 | 4.77 | 63.856361 |
| 3 | 266.69 | 5.81 | 4.65 | 64.99 | 0.29 | 10.26 | 1.02 | 74.060222 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.6 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 88.56 | 0.35 | air |  |
| 3 | 93.13 | 9.8 | 1.49699 / 81.6 | element 2 |
| 4 | -299.27 | 0.12 | air |  |
| 5 | 64.35 | 5.8 | 1.69679 / 55.5 | element 3 |
| 6 | 162.66 | d6 | air |  |
| 7 | 52.5 | 1.8 | 1.77249 / 49.6 | element 4 |
| 8 | 17.01 | 8.76 | air |  |
| 9 | -43.28 | 1.4 | 1.804 / 46.6 | element 5 |
| 10 | 40.35 | 0.15 | air |  |
| 11 | 30.33 | 5.2 | 1.84665 / 23.8 | element 6 |
| 12 | -47.31 | 1.54 | air |  |
| 13 | -27.93 | 1.4 | 1.88299 / 40.8 | element 7 |
| 14 | -236.32 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 75.11 | 2.4 | 1.51633 / 64.2 | element 8 |
| 17 | -92.52 | 0.2 | air |  |
| 18 | 45.75 | 3.8 | 1.51453 / 54.7 | element 9 |
| 19 | -26.04 | 1.3 | 1.834 / 37.2 | element 10 |
| 20 | -59.42 | 0.2 | air |  |
| 21 | 19.34 | 3.3 | 1.51453 / 54.7 | element 11 |
| 22 | 80.34 | 1.2 | 1.834 / 37.2 | element 12 |
| 23 | 20.11 | d23 | air |  |
| 24 | 730.48 | 4.7 | 1.60342 / 38 | element 13 |
| 25 | -23.22 | 1.65 | air |  |
| 26 | -20.74 | 1.8 | 1.84665 / 23.8 | element 14 |
| 27 | -45.59 | 0.2 | air |  |
| 28 | 239.33 | 3.6 | 1.60311 / 60.7 | element 15 |
| 29 | -48.48 | d29 | air |  |
| 30 | 47.43 | 1.8 | 1.69679 / 55.5 | element 16 |
| 31 | 19.4 | 3 | 1.80518 / 25.4 | element 17 |
| 32 | 23.09 | 3.28 | air |  |
| 33 | 150.88 | 1.8 | 1.84665 / 23.8 | element 18 |
| 34 | 71.11 | 0.2 | air |  |
| 35 | 29.25 | 3.5 | 1.60311 / 60.7 | element 19 |
| 36 | 57.01 | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.71 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 88.86 | mm | 0.355 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 266.69 | mm | 1.07 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
