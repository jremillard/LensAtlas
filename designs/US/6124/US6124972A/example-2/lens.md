# Zoom lens, 15 elements, 76.53 to 291.99 mm, f/4.05 to 5.78

- lens: US6124972A/example-2
- source: US6124972A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.53 to 291.99
- f_number: 4.05 to 5.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 15 elements with spherical surfaces only. The focal length is 76.53 to 291.99 mm
at f/4.05 to 5.78. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 76.53 | 4.05 | not given | 4 | 26.33 | 4 | 35.64 | 20.82 | 39.616994 |
| 2 | 126.57 | not given | not given | 28.75 | 18.1 | 12.23 | 28.12 | 16.71 | 51.26207 |
| 3 | 291.99 | 5.78 | not given | 59 | 2.56 | 27.77 | 27.11 | 3.47 | 65.461104 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.46 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 70.46 | 6.1 | 1.51633 / 64.2 | element 2 |
| 3 | 896.98 | 0.2 | air |  |
| 4 | 110.38 | 5.4 | 1.48749 / 70.2 | element 3 |
| 5 | -444.29 | d5 | air |  |
| 6 | -103.08 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 79.32 | 2.8 | air |  |
| 8 | -70.54 | 1.5 | 1.60311 / 60.7 | element 5 |
| 9 | 43.52 | 3.6 | 1.84666 / 23.8 | element 6 |
| 10 | 188.82 | d10 | air |  |
| 11 | 70.72 | 4.1 | 1.60311 / 60.7 | element 7 |
| 12 | -95.89 | 0.2 | air |  |
| 13 | 69.47 | 4.6 | 1.60311 / 60.7 | element 8 |
| 14 | -58.59 | 1.5 | 1.834 / 37.2 | element 9 |
| 15 | 275.47 | 2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -56.86 | 2.5 | 1.51633 / 64.2 | element 10 |
| 18 | -84.28 | d18 | air |  |
| 19 | 137.95 | 5.4 | 1.60311 / 60.7 | element 11 |
| 20 | -33.51 | 1.5 | 1.76182 / 26.5 | element 12 |
| 21 | -91.67 | 0.2 | air |  |
| 22 | 66.61 | 3.3 | 1.60311 / 60.7 | element 13 |
| 23 | -2072.51 | d23 | air |  |
| 24 | -67.27 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 29.73 | 4 | 1.80518 / 25.4 | element 15 |
| 26 | 92.37 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.53 | mm | 0.306 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 126.57 | mm | 0.506 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 291.99 | mm | 1.17 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
