# Zoom lens, 12 elements, 28.89 to 135.99 mm, f/3.6 to 8.1

- lens: US5111338A/example-3
- source: US5111338A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.89 to 135.99
- f_number: 3.6 to 8.1
- half_field_deg: 37 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom Lens". It has 12 elements with spherical
surfaces only. The focal length is 28.89 to 135.99 mm at f/3.6 to 8.1, with a half field of 37 to
9.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d15 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 28.89 | 3.6 | 37 | 51.68 | 1.01 | 12.56 | 8.173061 |
| 2 | 73.8 | not given | not given | 13.34 | 3.7 | 3.56 | 37.071679 |
| 3 | 135.99 | 8.1 | 9.05 | 1.01 | 0.98 | 0.95 | 76.218566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.33 | 1.84 | 1.8061 / 40.9 | element 1 |
| 2 | 25.25 | 6.03 | air |  |
| 3 | 29.24 | 4.79 | 1.68893 / 31.1 | element 2 |
| 4 | 53.09 | d4 | air |  |
| 5 | 51.79 | 2.36 | 1.51633 / 64.1 | element 3 |
| 6 | -763.3 | 0.09 | air |  |
| 7 | 22.29 | 2.74 | 1.48749 / 70.2 | element 4 |
| 8 | 53.46 | 0.09 | air |  |
| 9 | 18.53 | 3.22 | 1.48749 / 70.2 | element 5 |
| 10 | 53.83 | 2.83 | air |  |
| 11 | infinity | 2.04 | air | stop |
| 12 | -2199.62 | 1.26 | 1.834 / 37.2 | element 6 |
| 13 | 15.97 | 1.22 | air |  |
| 14 | 36.17 | 2.98 | 1.56384 / 60.7 | element 7 |
| 15 | -55.7 | d15 | air |  |
| 16 | 34.64 | 2.88 | 1.53172 / 48.9 | element 8 |
| 17 | -32.42 | 0.07 | air |  |
| 18 | -41.65 | 0.77 | 1.8061 / 40.9 | element 9 |
| 19 | 113.33 | d19 | air |  |
| 20 | 161.11 | 3.63 | 1.64769 / 33.8 | element 10 |
| 21 | -32.76 | 3.91 | air |  |
| 22 | -22.67 | 1.34 | 1.71299 / 53.8 | element 11 |
| 23 | -94.1 | 0.6 | air |  |
| 24 | -61.2 | 1.67 | 1.6968 / 55.5 | element 12 |
| 25 | 70.58 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.89 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 73.8 | mm | 0.295 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 135.99 | mm | 0.544 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
