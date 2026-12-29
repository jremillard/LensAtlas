# Zoom lens, 13 elements, 1 to 5.52 mm, f/1.25 to 1.77

- lens: US4763998A/example-13
- source: US4763998A
- example: Example 13, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.77
- half_field_deg: 25.8 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.77, with a half field of
25.8 to 5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 25.8 | 0.2589 | 2.7421 | 1.655 | 0.4584 | 0.875816 |
| 2 | 2.74 | not given | not given | 1.7667 | 1.2343 | 0.8987 | 1.2146 | 0.875835 |
| 3 | 5.52 | 1.77 | 5 | 2.4152 | 0.5858 | 0.1426 | 1.9708 | 0.87575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1923 | 0.2171 | 1.80518 / 25.4 | element 1 |
| 2 | 5.1674 | 0.6936 | 1.51633 / 64.1 | element 2 |
| 3 | -8.8452 | 0.0181 | air |  |
| 4 | 3.2259 | 0.3559 | 1.63854 / 55.4 | element 3 |
| 5 | 7.8033 | d5 | air |  |
| 6 | -10.838 | 0.1206 | 1.7859 / 44.2 | element 4 |
| 7 | 1.81 | 0.3607 | air |  |
| 8 | -3.2322 | 0.1086 | 1.60311 / 60.7 | element 5 |
| 9 | 1.9383 | 0.38 | 1.84666 / 23.9 | element 6 |
| 10 | 18.3253 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.0362 | 0.4463 | 1.65844 / 50.9 | element 7 |
| 13 | -3.3229 | 0.0181 | air |  |
| 14 | 3.3031 | 0.6152 | 1.65844 / 50.9 | element 8 |
| 15 | -2.694 | 0.1206 | 1.84666 / 23.9 | element 9 |
| 16 | 32.6153 | d16 | air |  |
| 17 | -1.9274 | 0.1206 | 1.51633 / 64.1 | element 10 |
| 18 | 12.216 | 0.8974 | air |  |
| 19 | 8.6309 | 0.4222 | 1.65844 / 50.9 | element 11 |
| 20 | -2.7877 | 0.0181 | air |  |
| 21 | 2.4131 | 0.1206 | 1.84666 / 23.9 | element 12 |
| 22 | 1.4212 | 0.1435 | air |  |
| 23 | 2.2034 | 0.4584 | 1.6968 / 55.5 | element 13 |
| 24 | -6.8488 | 0.2413 | air |  |
| 25 | infinity | 0.6634 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 2.74 | mm | 0.011 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
