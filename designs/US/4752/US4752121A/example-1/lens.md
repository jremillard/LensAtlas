# Zoom lens, 17 elements, 100 to 383 mm, f/5.6

- lens: US4752121A/example-1
- source: US4752121A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 383
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 100 to 383 mm at f/5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 12.677 | 58.264 | 29.021 | 74.24793 |
| 2 | 214 | 5.6 | not given | 59.776 | 35.229 | 4.957 | 74.321618 |
| 3 | 383 | 5.6 | not given | 78.003 | 1.087 | 20.872 | 74.524573 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.12 | 7.11 | 1.51633 / 64.1 | element 1 |
| 2 | -906.29 | 0.3 | air |  |
| 3 | 77.24 | 3.04 | 1.80518 / 25.4 | element 2 |
| 4 | 53.65 | 10.41 | 1.48749 / 70.1 | element 3 |
| 5 | 646.02 | 0.49 | air |  |
| 6 | 430.3 | 2.53 | 1.51633 / 64.1 | element 4 |
| 7 | 82.53 | 3.73 | 1.5927 / 35.3 | element 5 |
| 8 | 115.69 | d8 | air |  |
| 9 | -388.37 | 1.57 | 1.6968 / 55.5 | element 6 |
| 10 | 53.83 | 3.1 | air |  |
| 11 | -59.4 | 1.47 | 1.6968 / 55.5 | element 7 |
| 12 | 54.26 | 3.43 | 1.80518 / 25.4 | element 8 |
| 13 | -722.7 | d13 | air |  |
| 14 | 154.3 | 3.73 | 1.51633 / 64.1 | element 9 |
| 15 | -77.84 | 0.19 | air |  |
| 16 | -824.64 | 4.42 | 1.51633 / 64.1 | element 10 |
| 17 | -50.51 | 1.67 | 1.8061 / 40.9 | element 11 |
| 18 | -189.02 | d18 | air |  |
| 19 | 38.72 | 3.51 | 1.61375 / 56.4 | element 12 |
| 20 | 74.6 | 1.27 | air |  |
| 21 | 50.37 | 1.92 | 1.80518 / 25.4 | element 13 |
| 22 | 26.78 | 3.89 | 1.62606 / 39.2 | element 14 |
| 23 | 65.44 | 41.63 | air |  |
| 24 | 79.68 | 2.92 | 1.51633 / 64.1 | element 15 |
| 25 | -141.74 | 2.1 | air |  |
| 26 | -36.61 | 1.42 | 1.7725 / 49.6 | element 16 |
| 27 | 69.94 | 4.37 | 1.6727 / 32.1 | element 17 |
| 28 | -89.73 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 383 | mm | 1.53 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
