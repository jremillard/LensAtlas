# Zoom lens, 11 elements, 7.21 to 20.38 mm, f/1.8 to 2.3

- lens: US4838666A/example-4
- source: US4838666A
- example: Example 4, in text.md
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
| 1 | 7.21 | 1.8 | 37.35 | 40.64 | 1.2 | 6.155183 |
| 2 | 10.09 | not given | not given | 24.59 | 6.95 | 6.154703 |
| 3 | 20.38 | 2.3 | 15.1 | 4.33 | 27.45 | 6.162544 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.953 | 4 | 1.60311 / 60.7 | element 1 |
| 2 | 609.525 | 0.15 | air |  |
| 3 | 49.599 | 2.3 | 1.804 / 46.6 | element 2 |
| 4 | 14.829 | 7.2 | air |  |
| 5 | -1544.203 | 2.7 | 1.63636 / 35.4 | element 3 |
| 6 | -47.568 | 0.9 | air |  |
| 7 | -89.419 | 1.4 | 1.83481 / 42.7 | element 4 |
| 8 | 17.48 | 1.2 | air |  |
| 9 | 17.116 | 3 | 1.84666 / 23.9 | element 5 |
| 10 | 31.253 | d10 | air |  |
| 11 | infinity | 1.6 | air | stop |
| 12 | 49.665 | 8.5 | 1.79952 / 42.2 | element 6 |
| 13 | -52.207 | 1.71 | air |  |
| 14 | -15.641 | 13.3 | 1.60342 / 38 | element 7 |
| 15 | -23.366 | 0.15 | air |  |
| 16 | 107.656 | 1.4 | 1.84666 / 23.9 | element 8 |
| 17 | 24.734 | 0.3 | air |  |
| 18 | 26.927 | 5.7 | 1.804 / 46.6 | element 9 |
| 19 | -53.577 | d19 | air |  |
| 20 | 27.067 | 1.2 | 1.80518 / 25.4 | element 10 |
| 21 | 15.32 | 3.4 | 1.51633 / 64.1 | element 11 |
| 22 | 179.461 | 14 | air |  |
| 23 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.21 | mm | 0.0288 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 23.72 | mm | 0.0949 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.72 | mm | 0.0949 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 20.38 | mm | 0.0815 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 23.72 | mm | 0.0949 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
