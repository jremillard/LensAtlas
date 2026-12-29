# Zoom lens, 14 elements, 8.28 to 76.29 mm, f/1.4 to 1.7

- lens: US4998809A/example-1
- source: US4998809A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.28 to 76.29
- f_number: 1.4 to 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image-stabilizing optical device". It has 14
elements with spherical surfaces only. The focal length is 8.28 to 76.29 mm at f/1.4 to 1.7. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 8.28 | 1.4 | not given | 1.19 | 35.46 | 3.44 | 5.510139 |
| 2 | 76.29 | 1.7 | not given | 34.54 | 3.65 | 1.89 | 5.51806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.07 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 45.63 | 9.3 | 1.60311 / 60.7 | element 2 |
| 3 | -163.62 | 0.15 | air |  |
| 4 | 40.88 | 5 | 1.62299 / 58.1 | element 3 |
| 5 | 121.42 | d5 | air |  |
| 6 | 163.97 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 14.67 | 4.54 | air |  |
| 8 | -18.14 | 1 | 1.71299 / 53.8 | element 5 |
| 9 | 17.54 | 3.5 | 1.84666 / 23.9 | element 6 |
| 10 | -93.94 | d10 | air |  |
| 11 | -24.06 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -134.02 | d12 | air |  |
| 13 | 105.88 | 3.9 | 1.71299 / 53.8 | element 8 |
| 14 | -27.07 | 1.3 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 38.07 | 3.2 | 1.62299 / 58.1 | element 9 |
| 17 | -156.99 | 1.85 | air |  |
| 18 | -24.96 | 1.2 | 1.84666 / 23.9 | element 10 |
| 19 | -74.34 | 0.15 | air |  |
| 20 | 22.98 | 4 | 1.62299 / 58.1 | element 11 |
| 21 | 944.98 | 10.98 | air |  |
| 22 | 23.3 | 1 | 1.80518 / 25.4 | element 12 |
| 23 | 11.75 | 1.88 | air |  |
| 24 | 871.81 | 2.5 | 1.51633 / 64.1 | element 13 |
| 25 | -46.29 | 0.15 | air |  |
| 26 | 15.91 | 3.6 | 1.62299 / 58.1 | element 14 |
| 27 | infinity | 5 | air |  |
| 28 | infinity | 6 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.28 | mm | 0.0331 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 76.29 | mm | 0.305 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 35.54 for d5 of position 2, a misprint of 34.54: with 34.54 the printed focal
  length follows, and the image stays where it is.
