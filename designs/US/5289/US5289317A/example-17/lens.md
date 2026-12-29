# Zoom lens, 10 elements, 36.2 to 130.52 mm, f/3.6 to 8.1

- lens: US5289317A/example-17
- source: US5289317A
- example: Example 17, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 130.52
- f_number: 3.6 to 8.1
- half_field_deg: 30.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.2 to 130.52 mm at f/3.6 to 8.1, with a half field of
30.85 to 9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | 30.85 | 24.24 | 13.49 | 9.933356 |
| 2 | 76.71 | not given | not given | 8.71 | 3.97 | 42.317021 |
| 3 | 130.52 | 8.1 | 9.4 | 0.99 | 0.48 | 80.083616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.35 | 1.75 | 1.804 / 46.6 | element 1 |
| 2 | 27.02 | 2.02 | air |  |
| 3 | 29.8 | 5.04 | 1.69895 / 30.1 | element 2 |
| 4 | 1478.05 | d4 | air |  |
| 5 | 39.14 | 3.15 | 1.51633 / 64.1 | element 3 |
| 6 | -79.32 | 0.2 | air |  |
| 7 | 30.57 | 5.62 | 1.58267 / 46.4 | element 4 |
| 8 | -27.06 | 1.6 | 1.84666 / 23.9 | element 5 |
| 9 | 351.1 | 6.42 | air |  |
| 10 | infinity | 1.14 | air | stop |
| 11 | 72.18 | 1.33 | 1.834 / 37.2 | element 6 |
| 12 | 25.68 | 0.7 | air |  |
| 13 | 55.31 | 2.32 | 1.68893 / 31.1 | element 7 |
| 14 | -47.77 | d14 | air |  |
| 15 | 97.8 | 3.21 | 1.59551 / 39.2 | element 8 |
| 16 | -35.21 | 0.18 | air |  |
| 17 | 218.03 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 40.9 | 5.41 | air |  |
| 19 | -15.49 | 1.5 | 1.60311 / 60.7 | element 10 |
| 20 | -104.28 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 76.71 | mm | 0.307 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 130.52 | mm | 0.522 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
