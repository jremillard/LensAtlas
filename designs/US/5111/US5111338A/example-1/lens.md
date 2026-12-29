# Zoom lens, 15 elements, 28.95 to 135.89 mm, f/3.6 to 8.1

- lens: US5111338A/example-1
- source: US5111338A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 135.89
- f_number: 3.6 to 8.1
- half_field_deg: 37 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom Lens". It has 15 elements with spherical
surfaces only. The focal length is 28.95 to 135.89 mm at f/3.6 to 8.1, with a half field of 37 to
9.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.95 | 3.6 | 37 | 38.1 | 0.9 | 16.58 | 8.224128 |
| 2 | 75.08 | not given | not given | 8.09 | 5.15 | 10.98 | 39.105837 |
| 3 | 135.89 | 8.1 | 9.05 | 1.01 | 11.52 | 2.58 | 85.425838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.43 | 4.62 | 1.69895 / 30.1 | element 1 |
| 2 | 348.33 | 0.18 | air |  |
| 3 | 40.72 | 1.8 | 1.834 / 37.2 | element 2 |
| 4 | 28.22 | 7.68 | air |  |
| 5 | 1199.63 | 1.8 | 1.8061 / 40.9 | element 3 |
| 6 | 25.48 | 6.75 | air |  |
| 7 | 29.28 | 3.23 | 1.72825 / 28.5 | element 4 |
| 8 | 52.34 | d8 | air |  |
| 9 | 54.62 | 2.68 | 1.51633 / 64.1 | element 5 |
| 10 | -746.51 | 0.1 | air |  |
| 11 | 25.99 | 3.46 | 1.51633 / 64.1 | element 6 |
| 12 | 103.73 | 0.1 | air |  |
| 13 | 21.21 | 3.13 | 1.51633 / 64.1 | element 7 |
| 14 | 66.09 | 1.99 | air |  |
| 15 | infinity | 2.09 | air | stop |
| 16 | -82.56 | 2.3 | 1.77258 / 49.6 | element 8 |
| 17 | -34.23 | 1 | 1.72342 / 37.9 | element 9 |
| 18 | 18.55 | 1.88 | air |  |
| 19 | 165.34 | 3.3 | 1.56384 / 60.7 | element 10 |
| 20 | -29.27 | d20 | air |  |
| 21 | 65.37 | 2.68 | 1.53172 / 48.9 | element 11 |
| 22 | -55.79 | 1 | 1.79952 / 42.2 | element 12 |
| 23 | -222.98 | d23 | air |  |
| 24 | 120.21 | 5.17 | 1.64769 / 33.8 | element 13 |
| 25 | -30.4 | 0.87 | air |  |
| 26 | -30.62 | 1.2 | 1.7859 / 44.2 | element 14 |
| 27 | -506.09 | 3.25 | air |  |
| 28 | -35.44 | 1.5 | 1.7859 / 44.2 | element 15 |
| 29 | -169.87 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 75.08 | mm | 0.3 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 135.89 | mm | 0.544 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
