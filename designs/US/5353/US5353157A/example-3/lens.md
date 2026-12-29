# Zoom lens, 11 elements, 1 to 7.71 mm, f/2.05 to 2.83

- lens: US5353157A/example-3
- source: US5353157A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.71
- f_number: 2.05 to 2.83
- half_field_deg: 23.95 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 1 to 7.71 mm at f/2.05 to 2.83, with a half field
of 23.95 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 23.95 | 0.21 | 2.93 | 1.46 | 1.097117 |
| 2 | 2.01 | not given | not given | 1.25 | 1.89 | 1.16 | 1.402337 |
| 3 | 7.71 | 2.83 | 3.3 | 2.51 | 0.63 | 1.77 | 0.793177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0315 | 0.1667 | 1.80518 / 25.4 | element 1 |
| 2 | 3.3249 | 0.75 | 1.51633 / 64.1 | element 2 |
| 3 | -7.7696 | 0.0278 | air |  |
| 4 | 2.501 | 0.4028 | 1.60311 / 60.7 | element 3 |
| 5 | 5.9842 | d5 | air |  |
| 6 | 18.3188 | 0.1111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.0726 | 0.4902 | air |  |
| 8 | -1.4958 | 0.0972 | 1.6968 / 55.5 | element 5 |
| 9 | 1.4958 | 0.3889 | 1.84666 / 23.9 | element 6 |
| 10 | -13.6255 | d10 | air |  |
| 11 | infinity | 0.2778 | air | stop |
| 12 | 3.1523 | 0.3333 | 1.65844 / 50.9 | element 7 |
| 13 | -4.3235 | 0.0862 | air |  |
| 14 | -2.0668 | 0.1111 | 1.80518 / 25.4 | element 8 |
| 15 | -2.8224 | d15 | air |  |
| 16 | 3.8221 | 0.1111 | 1.84666 / 23.9 | element 9 |
| 17 | 1.5873 | 0.3889 | 1.51633 / 64.1 | element 10 |
| 18 | -4.1634 | 0.0208 | air |  |
| 19 | 2.8249 | 0.2778 | 1.51633 / 64.1 | element 11 |
| 20 | 33.6607 | 0.6944 | air |  |
| 21 | infinity | 0.8333 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.01 | mm | 0.00804 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.71 | mm | 0.0308 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
