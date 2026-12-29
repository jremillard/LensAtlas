# Zoom lens, 12 elements, 103 to 292.96 mm, f/4.5 to 5.7

- lens: US5241421A/example-4
- source: US5241421A
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 292.96
- f_number: 4.5 to 5.7
- half_field_deg: 11.85 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 103 to 292.96 mm at f/4.5 to 5.7, with a half field of 11.85 to
4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 11.85 | 3.65 | 29.28 | 3.03 | 27.35 | 45.678171 |
| 2 | 165.12 | not given | not given | 27.42 | 16.39 | 15.92 | 19.1 | 53.894308 |
| 3 | 292.96 | 5.7 | 4.2 | 52.15 | 7.69 | 24.62 | 2.35 | 70.674534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.724 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 82.302 | 7.2 | 1.48749 / 70.2 | element 2 |
| 3 | -177.453 | 0.2 | air |  |
| 4 | 59.809 | 4.4 | 1.48749 / 70.2 | element 3 |
| 5 | 124.275 | d5 | air |  |
| 6 | -85.06 | 1.4 | 1.83481 / 42.7 | element 4 |
| 7 | 30.673 | 2.06 | air |  |
| 8 | 35.51 | 3.6 | 1.80518 / 25.4 | element 5 |
| 9 | 448.95 | d9 | air |  |
| 10 | infinity | 8.5 | air | stop |
| 11 | -404.542 | 1.6 | 1.84666 / 23.9 | element 6 |
| 12 | 92.96 | 2.6 | air |  |
| 13 | 108.027 | 5.3 | 1.6223 / 53.2 | element 7 |
| 14 | -41.619 | d14 | air |  |
| 15 | 39.067 | 6.5 | 1.48749 / 70.2 | element 8 |
| 16 | -41.803 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -103.789 | d17 | air |  |
| 18 | -582.258 | 1.1 | 1.83481 / 42.7 | element 10 |
| 19 | 43.221 | 1.15 | air |  |
| 20 | -209.081 | 1.1 | 1.83481 / 42.7 | element 11 |
| 21 | 23.941 | 2.9 | 1.76182 / 26.5 | element 12 |
| 22 | -831.9 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 165.12 | mm | 0.66 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 292.96 | mm | 1.17 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
