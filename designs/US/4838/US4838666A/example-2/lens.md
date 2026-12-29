# Zoom lens, 13 elements, 7.21 to 20.38 mm, f/1.8 to 2.8

- lens: US4838666A/example-2
- source: US4838666A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.21 to 20.38
- f_number: 1.8 to 2.8
- half_field_deg: 37.35 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens of long back focal
distance". It has 13 elements with spherical surfaces only. The focal length is 7.21 to 20.38 mm at
f/1.8 to 2.8, with a half field of 37.35 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d22 | d27 |
|---|---|---|---|---|---|---|
| 1 | 7.21 | 1.8 | 37.35 | 34.06 | 0.84 | 6.314089 |
| 2 | 10.09 | not given | not given | 19.62 | 8.74 | 6.31242 |
| 3 | 20.38 | 2.8 | 15.1 | 1.42 | 36.89 | 6.296018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.555 | 4.5 | 1.60311 / 60.7 | element 1 |
| 2 | 783.433 | 0.15 | air |  |
| 3 | 44.044 | 2.5 | 1.804 / 46.6 | element 2 |
| 4 | 15.56 | 8 | air |  |
| 5 | -158.601 | 3 | 1.63636 / 35.4 | element 3 |
| 6 | -39.277 | 1 | air |  |
| 7 | -79.079 | 1.5 | 1.83481 / 42.7 | element 4 |
| 8 | 19.633 | 2.5 | air |  |
| 9 | 18.488 | 3.28 | 1.84666 / 23.9 | element 5 |
| 10 | 28.051 | d10 | air |  |
| 11 | 44.243 | 3 | 1.80518 / 25.4 | element 6 |
| 12 | -142.33 | 0.8 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 91.99 | 3 | 1.60311 / 60.7 | element 7 |
| 15 | -91.99 | 1.17 | air |  |
| 16 | -17.877 | 2.09 | 1.80518 / 25.4 | element 8 |
| 17 | -39.257 | 12.38 | 1.62606 / 39.2 | element 9 |
| 18 | -28.265 | 0.15 | air |  |
| 19 | 117.819 | 1.41 | 1.84666 / 23.9 | element 10 |
| 20 | 24.453 | 3.41 | air |  |
| 21 | 36.285 | 3.5 | 1.7725 / 49.6 | element 11 |
| 22 | -36.285 | d22 | air |  |
| 23 | 24.708 | 1.2 | 1.80518 / 25.4 | element 12 |
| 24 | 15.22 | 2.8 | 1.51633 / 64.1 | element 13 |
| 25 | 3439.828 | 14 | air |  |
| 26 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.21 | mm | 0.0288 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 23.88 | mm | 0.0955 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.88 | mm | 0.0955 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 20.38 | mm | 0.0815 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 23.88 | mm | 0.0955 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
