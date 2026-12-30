# Viewfinder, 12 elements, 13.34 to 63.38 mm

- lens: US4544250A/table-1
- source: US4544250A
- example: Table 1, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.34 to 63.38
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Optical system for camera with a
viewfinder". It has 12 elements with spherical surfaces only. The focal length is 13.34 to 63.38 mm.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 13.34 | not given | not given | 1.53 | 20.04 | 7.28 |
| 2 | 36.02 | not given | not given | 16.34 | 11.62 | 0.88 |
| 3 | 63.38 | not given | not given | 20.1 | 1.48 | 7.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.78 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 36.48 | 7.9 | 1.58913 / 61 | element 2 |
| 3 | -98.96 | 0.15 | air |  |
| 4 | 28.34 | 4.8 | 1.58913 / 61 | element 3 |
| 5 | 92.83 | d5 | air |  |
| 6 | -743 | 0.9 | 1.697 / 48.5 | element 4 |
| 7 | 12.49 | 2.88 | air |  |
| 8 | -16.9 | 0.9 | 1.6935 / 53.2 | element 5 |
| 9 | 12.94 | 4 | 1.80518 / 25.4 | element 6 |
| 10 | -860.62 | d10 | air |  |
| 11 | 39.17 | 5.2 | 1.62374 / 47.1 | element 7 |
| 12 | -17.26 | 0.9 | 1.80518 / 25.4 | element 8 |
| 13 | -42.56 | d13 | air |  |
| 14 | infinity | 7.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 2 | air |  |
| 16 | infinity | 2.5 | air | stop |
| 17 | 31.3 | 2.7 | 1.713 / 53.8 | element 9 |
| 18 | -65.65 | 1.8 | air |  |
| 19 | -27.22 | 1.6 | 1.80518 / 25.4 | element 10 |
| 20 | -46.68 | 16 | air |  |
| 21 | 21.08 | 0.9 | 1.84666 / 23.9 | element 11 |
| 22 | 12.95 | 1.5 | air |  |
| 23 | 16.98 | 2.8 | 1.6968 / 55.5 | element 12 |
| 24 | -80.24 | 5 | air |  |
| 25 | infinity | 5 | 1.51633 / 64.1 |  |
| 26 | infinity | 5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.34 | mm | 0.0534 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 36.02 | mm | 0.144 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 63.38 | mm | 0.254 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
