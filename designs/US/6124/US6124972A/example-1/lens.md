# Zoom lens, 16 elements, 76.51 to 292 mm, f/4 to 5.86

- lens: US6124972A/example-1
- source: US6124972A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.51 to 292
- f_number: 4 to 5.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 16 elements with spherical surfaces only. The focal length is 76.51 to 292 mm at
f/4 to 5.86. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 76.51 | 4 | not given | 4 | 36.01 | 3 | 30.24 | 16.09 | 39.976091 |
| 2 | 135 | not given | not given | 28.11 | 21.37 | 17.63 | 16.59 | 12.99 | 56.732536 |
| 3 | 292 | 5.86 | not given | 59 | 2.49 | 36.52 | 15.51 | 2.99 | 67.842087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.34 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 65.53 | 6.6 | 1.51633 / 64.2 | element 2 |
| 3 | 1941.34 | 0.2 | air |  |
| 4 | 212.98 | 4.2 | 1.48749 / 70.2 | element 3 |
| 5 | -305.81 | d5 | air |  |
| 6 | -115.87 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 131.18 | 2.8 | air |  |
| 8 | -57.65 | 1.5 | 1.60311 / 60.7 | element 5 |
| 9 | 60.38 | 3.4 | 1.84666 / 23.8 | element 6 |
| 10 | 313.25 | d10 | air |  |
| 11 | 366.28 | 3.4 | 1.48749 / 70.2 | element 7 |
| 12 | -89.07 | 0.2 | air |  |
| 13 | 50.08 | 5.2 | 1.60311 / 60.7 | element 8 |
| 14 | -90.47 | 1.5 | 1.834 / 37.2 | element 9 |
| 15 | -5450.6 | 2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -85.14 | 2.5 | 1.51633 / 64.2 | element 10 |
| 18 | -114.6 | d18 | air |  |
| 19 | 124.6 | 4.4 | 1.60311 / 60.7 | element 11 |
| 20 | -38.67 | 1.5 | 1.80518 / 25.4 | element 12 |
| 21 | -181.93 | 0.2 | air |  |
| 22 | 56.62 | 3.4 | 1.51633 / 64.2 | element 13 |
| 23 | -206.31 | d23 | air |  |
| 24 | -51.93 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 71.28 | 1.4 | air |  |
| 26 | 641.53 | 4 | 1.80518 / 25.4 | element 15 |
| 27 | -38.69 | 1.5 | 1.6968 / 55.5 | element 16 |
| 28 | -907.33 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.51 | mm | 0.306 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
