# Zoom lens, 12 elements, 51.24 to 194 mm, f/4.48 to 6.14

- lens: US7274519B2/example-3
- source: US7274519B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.24 to 194
- f_number: 4.48 to 6.14
- half_field_deg: 16.9 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 51.24 to 194 mm at f/4.48 to 6.14, with a half field of
16.9 to 4.35 degrees. The table gives 3 positions.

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
| 1 | 51.24 | 4.48 | 16.9 | 0.1 | 23.7 | 38.641236 |
| 2 | 134.9 | not given | not given | 32.4 | 7.9 | 51.421919 |
| 3 | 194 | 6.14 | 4.35 | 37.4 | 0.9 | 63.271756 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.49 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 47.31 | 4.4 | 1.497 / 81.6 | element 2 |
| 3 | 688.58 | 0.1 | air |  |
| 4 | 67.55 | 4.3 | 1.4875 / 70.2 | element 3 |
| 5 | -180.79 | d5 | air |  |
| 6 | -2143.83 | 1 | 1.651 / 56.2 | element 4 |
| 7 | 52.85 | 2.6 | air |  |
| 8 | -32.61 | 1 | 1.6204 / 60.3 | element 5 |
| 9 | 20.23 | 2.9 | 1.7552 / 27.5 | element 6 |
| 10 | 60.22 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 90.67 | 2.8 | 1.4875 / 70.2 | element 7 |
| 13 | -52.05 | 0.1 | air |  |
| 14 | 23.77 | 4.8 | 1.5163 / 64.2 | element 8 |
| 15 | -40.47 | 1 | 1.7552 / 27.5 | element 9 |
| 16 | 873.28 | 27 | air |  |
| 17 | 45.8 | 1 | 1.651 / 56.2 | element 10 |
| 18 | 20.63 | 2.9 | 1.5814 / 40.8 | element 11 |
| 19 | -116.29 | 1.3 | air |  |
| 20 | -20.08 | 1.5 | 1.744 / 44.8 | element 12 |
| 21 | -61.4 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.24 | mm | 0.205 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
