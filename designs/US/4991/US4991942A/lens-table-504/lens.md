# Zoom lens, 11 elements, 11.22 to 34.28 mm, f/2 to 2.4

- lens: US4991942A/lens-table-504
- source: US4991942A
- example: Lens table 504, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.22 to 34.28
- f_number: 2 to 2.4
- half_field_deg: 26.1 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 11.22 to 34.28 mm at f/2 to 2.4, with a half field of 26.1 to 9.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 11.22 | 2 | 26.1 | 1.4 | 16.91 | 5.63 | 5 |
| 2 | 18.79 | not given | not given | 8.98 | 9.33 | 3.59 | 7.04 |
| 3 | 34.28 | 2.4 | 9.1 | 16.56 | 1.75 | 1.58 | 9.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.08 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 44.27 | 5.5 | 1.51633 / 64.1 | element 2 |
| 3 | -87.55 | 0.2 | air |  |
| 4 | 24.8 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 48.36 | d5 | air |  |
| 6 | 41.08 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 13.79 | 2.88 | air |  |
| 8 | -24.91 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 15.44 | 1.65 | air |  |
| 10 | 20.28 | 2.6 | 1.84666 / 23.9 | element 6 |
| 11 | -1117.47 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 30.9 | 1.2 | 1.7552 / 27.5 | element 7 |
| 14 | 16.34 | 0.81 | air |  |
| 15 | 34.86 | 2.7 | 1.7725 / 49.6 | element 8 |
| 16 | -38.14 | 0.15 | air |  |
| 17 | 12.03 | 3.1 | 1.6968 / 55.5 | element 9 |
| 18 | 36.34 | 2.72 | air |  |
| 19 | 47.72 | 3 | 1.84666 / 23.9 | element 10 |
| 20 | 10.71 | 1.4 | air |  |
| 21 | 30.17 | 4 | 1.6968 / 55.5 | element 11 |
| 22 | -20.37 | d22 | air |  |
| 23 | infinity | 7.3 | 1.51633 / 64.1 |  |
| 24 | infinity | 5.84 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.22 | mm | 0.0449 | printed | lens table of Lens table 504 in text.md |
| f_2 | focal length | position 2 | 18.79 | mm | 0.0752 | printed | lens table of Lens table 504 in text.md |
| f_3 | focal length | position 3 | 34.28 | mm | 0.137 | printed | lens table of Lens table 504 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
