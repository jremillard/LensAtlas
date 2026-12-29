# Zoom lens, 11 elements, 7.21 to 20.38 mm, f/1.8 to 2.3

- lens: US4838666A/example-1
- source: US4838666A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.21 to 20.38
- f_number: 1.8 to 2.3
- half_field_deg: 37.35 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens of long back focal
distance". It has 11 elements with spherical surfaces only. The focal length is 7.21 to 20.38 mm at
f/1.8 to 2.3, with a half field of 37.35 to 15.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d19 | d24 |
|---|---|---|---|---|---|---|
| 1 | 7.21 | 1.8 | 37.35 | 39.86 | 1.2 | 6.153817 |
| 2 | 10.09 | not given | not given | 23.91 | 9.04 | 6.16467 |
| 3 | 20.38 | 2.3 | 15.1 | 3.87 | 37.01 | 6.158885 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.59 | 4 | 1.60311 / 60.7 | element 1 |
| 2 | -1162.871 | 0.15 | air |  |
| 3 | 51.644 | 2.3 | 1.804 / 46.6 | element 2 |
| 4 | 14.517 | 7.2 | air |  |
| 5 | 1193.208 | 3.2 | 1.6727 / 32.1 | element 3 |
| 6 | -39.958 | 0.9 | air |  |
| 7 | -57.505 | 1.4 | 1.83481 / 42.7 | element 4 |
| 8 | 21.984 | 1.2 | air |  |
| 9 | 18.05 | 3 | 1.84666 / 23.9 | element 5 |
| 10 | 28.299 | d10 | air |  |
| 11 | infinity | 1.6 | air | stop |
| 12 | 41.699 | 8.5 | 1.7725 / 49.6 | element 6 |
| 13 | -57.226 | 2.28 | air |  |
| 14 | -16.778 | 13.3 | 1.51633 / 64.1 | element 7 |
| 15 | -29.208 | 0.15 | air |  |
| 16 | 244.688 | 1.4 | 1.84666 / 23.9 | element 8 |
| 17 | 25.824 | 2.7 | air |  |
| 18 | 36.251 | 5.7 | 1.804 / 46.6 | element 9 |
| 19 | -36.251 | d19 | air |  |
| 20 | 26.18 | 1.2 | 1.80518 / 25.4 | element 10 |
| 21 | 15.849 | 3.8 | 1.51633 / 64.1 | element 11 |
| 22 | 4169.523 | 14.3 | air |  |
| 23 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.21 | mm | 0.0288 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 24.02 | mm | 0.0961 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 24.02 | mm | 0.0961 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 20.38 | mm | 0.0815 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 24.02 | mm | 0.0961 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
