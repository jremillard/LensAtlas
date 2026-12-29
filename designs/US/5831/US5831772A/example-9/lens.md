# Zoom lens, 10 elements, 39 to 104.28 mm, f/3.6 to 8.2

- lens: US5831772A/example-9
- source: US5831772A
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 104.28
- f_number: 3.6 to 8.2
- half_field_deg: 29 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 104.28 mm at f/3.6 to 8.2, with a half field of
29 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 29 | 3 | 10.43 | 7.069411 |
| 2 | 65.49 | not given | not given | 7.39 | 4.7 | 25.32691 |
| 3 | 104.28 | 8.2 | 11.7 | 14.94 | 1.09 | 47.792665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.17 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 39.5 | 0.5 | air |  |
| 3 | 25.68 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | -541.1 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -15.25 | 1 | 1.48749 / 70.2 | element 3 |
| 7 | 16.84 | 7.3 | 1.56138 / 45.2 | element 4 |
| 8 | -27.57 | 3.9 | air |  |
| 9 | -103.35 | 1.8 | 1.48749 / 70.2 | element 5 |
| 10 | -24.73 | 0.12 | air |  |
| 11 | 42.11 | 4.9 | 1.48749 / 70.2 | element 6 |
| 12 | -14.02 | 1.1 | 1.84666 / 23.9 | element 7 |
| 13 | -26.27 | d13 | air |  |
| 14 | -40.85 | 2.9 | 1.84666 / 23.8 | element 8 |
| 15 | -19.98 | 0.12 | air |  |
| 16 | -28.65 | 1.3 | 1.6968 / 55.5 | element 9 |
| 17 | 134.83 | 5.5 | air |  |
| 18 | -14.91 | 1.5 | 1.713 / 53.8 | element 10 |
| 19 | -77.88 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 65.49 | mm | 0.262 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 104.28 | mm | 0.417 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
