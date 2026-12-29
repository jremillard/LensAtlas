# Zoom lens, 15 elements, 77.6 to 295 mm, f/4.5 to 5.6

- lens: US4865434A/example-3
- source: US4865434A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.6 to 295
- f_number: 4.5 to 5.6
- half_field_deg: 15.6 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens capable of selecting a focal length
beyond a standard focal length range". It has 15 elements with spherical surfaces only. The focal
length is 77.6 to 295 mm at f/4.5 to 5.6, with a half field of 15.6 to 4.2 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d26 |
|---|---|---|---|---|---|---|
| 1 | 77.6 | 4.5 | 15.6 | 1.16 | 26.56 | 53.369119 |
| 2 | 194 | not given | not given | 59.65 | 13.18 | 53.371336 |
| 3 | 295 | 5.6 | 4.2 | 72.99 | 1.58 | 53.392884 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.99 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 90.65 | 7.8 | 1.60311 / 60.7 | element 2 |
| 3 | -495.06 | 0.1 | air |  |
| 4 | 111.68 | 4 | 1.49831 / 65 | element 3 |
| 5 | 1313.91 | d5 | air |  |
| 6 | -1965.21 | 3 | 1.76182 / 26.6 | element 4 |
| 7 | -54.06 | 1.5 | 1.834 / 37.2 | element 5 |
| 8 | 49.19 | 2.83 | air |  |
| 9 | -44.17 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 35.04 | 3 | 1.84666 / 23.9 | element 7 |
| 11 | -1012.1 | d11 | air |  |
| 12 | infinity | 1.59 | air | stop |
| 13 | 77.1 | 5 | 1.51633 / 64.1 | element 8 |
| 14 | -45.52 | 0.1 | air |  |
| 15 | 45.54 | 6.6 | 1.48749 / 70.2 | element 9 |
| 16 | -34.3 | 1.98 | 1.8061 / 40.9 | element 10 |
| 17 | 85.82 | 0.1 | air |  |
| 18 | 25.2 | 2.92 | 1.76182 / 26.6 | element 11 |
| 19 | 21.32 | 5.29 | 1.51633 / 64.1 | element 12 |
| 20 | 133.71 | 26.76 | air |  |
| 21 | -95.28 | 3.53 | 1.56732 / 42.8 | element 13 |
| 22 | -43.61 | 2.79 | air |  |
| 23 | -17.31 | 1.1 | 1.7725 / 49.6 | element 14 |
| 24 | -36.66 | 8.47 | air |  |
| 25 | 128.49 | 3.78 | 1.78472 / 25.7 | element 15 |
| 26 | 7255.88 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.6 | mm | 0.31 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 295 | mm | 1.18 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
