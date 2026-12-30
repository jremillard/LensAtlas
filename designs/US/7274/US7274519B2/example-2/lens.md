# Zoom lens, 12 elements, 49.9 to 194 mm, f/4.3 to 6.22

- lens: US7274519B2/example-2
- source: US7274519B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 49.9 to 194
- f_number: 4.3 to 6.22
- half_field_deg: 17.25 to 4.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 49.9 to 194 mm at f/4.3 to 6.22, with a half field of
17.25 to 4.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 49.9 | 4.3 | 17.25 | 0.5 | 24.5 | 38.852879 |
| 2 | 134.9 | not given | not given | 32.1 | 7.3 | 53.783809 |
| 3 | 194 | 6.22 | 4.345 | 37.5 | 0.1 | 64.808861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.57 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 48.61 | 4.3 | 1.497 / 81.6 | element 2 |
| 3 | 1418.47 | 0.1 | air |  |
| 4 | 65.58 | 4 | 1.4875 / 70.2 | element 3 |
| 5 | -207.26 | d5 | air |  |
| 6 | -229.99 | 1 | 1.651 / 56.2 | element 4 |
| 7 | 31.58 | 3.2 | air |  |
| 8 | -26.72 | 1 | 1.6204 / 60.3 | element 5 |
| 9 | 34.92 | 2.9 | 1.7552 / 27.5 | element 6 |
| 10 | -138.55 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 60.75 | 4.5 | 1.5163 / 64.2 | element 7 |
| 13 | -21.28 | 1 | 1.7552 / 27.5 | element 8 |
| 14 | -49.38 | 0.1 | air |  |
| 15 | 24.43 | 3.6 | 1.4875 / 70.2 | element 9 |
| 16 | 441.1 | 24.6 | air |  |
| 17 | 51.3 | 1 | 1.651 / 56.2 | element 10 |
| 18 | 19.42 | 3 | 1.5814 / 40.8 | element 11 |
| 19 | -95.28 | 1.5 | air |  |
| 20 | -17.4 | 1.5 | 1.744 / 44.8 | element 12 |
| 21 | -61.72 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.9 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
