# Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.7

- lens: US4781447A/example-2
- source: US4781447A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 73.7
- f_number: 3.6 to 6.7
- half_field_deg: 28.95 to 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Ultra compact zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 39.1 to 73.7 mm at f/3.6 to 6.7, with a half field of
28.95 to 16.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | 28.95 | 11.483 | 1.589 | 7.505195 |
| 2 | 53.7 | not given | not given | 5.793 | 18.872 | 7.50727 |
| 3 | 73.7 | 6.7 | 16.75 | 1.644 | 42.591 | 7.530678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.714 | 2.37 | 1.7859 / 43.9 | element 1 |
| 2 | 63.963 | 0.89 | air |  |
| 3 | -44.24 | 0.8 | 1.72 / 43.9 | element 2 |
| 4 | 13.577 | 4.53 | air |  |
| 5 | 37.064 | 0.75 | 1.84666 / 23.8 | element 3 |
| 6 | 16.879 | 2.83 | 1.7725 / 49.6 | element 4 |
| 7 | -22.914 | d7 | air |  |
| 8 | -40.236 | 3.4 | 1.60342 / 38 | element 5 |
| 9 | -16.606 | 2.57 | air |  |
| 10 | -14.144 | 1.33 | 1.741 / 52.6 | element 6 |
| 11 | 209.258 | d11 | air |  |
| 12 | 228.227 | 7.78 | 1.491 / 61.4 | element 7 |
| 13 | -46.913 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.7 | mm | 0.215 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 73.7 | mm | 0.295 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
