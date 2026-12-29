# Zoom lens, 15 elements, 28.8 to 136 mm, f/3.6 to 8.1

- lens: US5111338A/example-2
- source: US5111338A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 136
- f_number: 3.6 to 8.1
- half_field_deg: 37 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom Lens". It has 15 elements with spherical
surfaces only. The focal length is 28.8 to 136 mm at f/3.6 to 8.1, with a half field of 37 to 9.05
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 37 | 40.92 | 1.01 | 16.34 | 8.443567 |
| 2 | 74.55 | not given | not given | 9 | 6.13 | 10.41 | 38.932922 |
| 3 | 136 | 8.1 | 9.05 | 1 | 13.81 | 1.5 | 84.623383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.04 | 5.29 | 1.64769 / 33.8 | element 1 |
| 2 | 321.48 | 0.18 | air |  |
| 3 | 40.5 | 1.8 | 1.8061 / 40.9 | element 2 |
| 4 | 28.18 | 9.25 | air |  |
| 5 | 946.05 | 1.8 | 1.7859 / 44.2 | element 3 |
| 6 | 26.25 | 6.42 | air |  |
| 7 | 29.7 | 3.83 | 1.68893 / 31.1 | element 4 |
| 8 | 53.16 | d8 | air |  |
| 9 | 53.25 | 2.32 | 1.51633 / 64.1 | element 5 |
| 10 | 1346.96 | 0.1 | air |  |
| 11 | 25.57 | 3.84 | 1.51633 / 64.1 | element 6 |
| 12 | 137.49 | 0.1 | air |  |
| 13 | 21.77 | 3.71 | 1.51633 / 64.1 | element 7 |
| 14 | 64.43 | 1.87 | air |  |
| 15 | infinity | 1.85 | air | stop |
| 16 | -79.86 | 2.19 | 1.8061 / 40.9 | element 8 |
| 17 | -34.31 | 1 | 1.72342 / 37.9 | element 9 |
| 18 | 18.5 | 1.94 | air |  |
| 19 | 211.12 | 3.3 | 1.56384 / 60.7 | element 10 |
| 20 | -29.81 | d20 | air |  |
| 21 | 60.06 | 2.13 | 1.53172 / 48.9 | element 11 |
| 22 | -62.32 | 1 | 1.834 / 37.2 | element 12 |
| 23 | -347.29 | d23 | air |  |
| 24 | 127.97 | 5.19 | 1.63636 / 35.4 | element 13 |
| 25 | -28.85 | 0.92 | air |  |
| 26 | -30.06 | 1.2 | 1.7859 / 44.2 | element 14 |
| 27 | -330.78 | 4.01 | air |  |
| 28 | -36.44 | 1 | 1.7725 / 49.6 | element 15 |
| 29 | -156.14 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 74.55 | mm | 0.298 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
