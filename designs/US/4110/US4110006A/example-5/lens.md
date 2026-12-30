# Zoom lens, 19 elements, 150 to 600 mm, f/5.6

- lens: US4110006A/example-5
- source: US4110006A
- example: Example 5 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 150 to 600
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto type zoom lens". It has 19 elements
with spherical surfaces only. The focal length is 150 to 600 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d14 | d19 | d24 | d34 |
|---|---|---|---|---|---|
| 1 | 150 | 1.107 | 41.994 | 116.208 | 120.9824 |
| 2 | 300 | 99.318 | 29.69 | 30.3 | 120.9857 |
| 3 | 600 | 149.127 | 5.212 | 4.969 | 120.9851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 340.018 | 8.4 | 1.48749 / 70.1 | element 1 |
| 2 | -620.976 | 0.2 | air |  |
| 3 | 143.82 | 8.25 | 1.48749 / 70.1 | element 2 |
| 4 | 383.519 | 29.02 | air |  |
| 5 | 1280.48 | 4.3 | 1.8061 / 40.9 | element 3 |
| 6 | 227.437 | 3.91 | air |  |
| 7 | 370 | 4.3 | 1.8061 / 40.9 | element 4 |
| 8 | 183.549 | 39.67 | air |  |
| 9 | 372.5889 | 7.14 | 1.497 / 81.3 | element 5 |
| 10 | -570 | 0.2 | air |  |
| 11 | 156.967 | 6.21 | 1.497 / 81.3 | element 6 |
| 12 | 467.72 | 0.5 | air |  |
| 13 | 584.81 | 2 | 1.51633 / 64.1 | element 7 |
| 14 | 304.076 | d14 | air |  |
| 15 | -729.46 | 1.5 | 1.6425 / 58.4 | element 8 |
| 16 | 59.89 | 8.1 | air |  |
| 17 | -64.992 | 1.5 | 1.6425 / 58.4 | element 9 |
| 18 | 64.283 | 4.04 | 1.80518 / 25.4 | element 10 |
| 19 | 2448.36 | d19 | air |  |
| 20 | 475.05 | 4.41 | 1.60311 / 60.7 | element 11 |
| 21 | -75.81 | 0.2 | air |  |
| 22 | 126.668 | 5.29 | 1.48749 / 70.1 | element 12 |
| 23 | -78.138 | 1.5 | 1.834 / 37.2 | element 13 |
| 24 | infinity | d24 | air |  |
| 25 | 160.287 | 2.76 | 1.48749 / 70.1 | element 14 |
| 26 | -304.29 | 3.65 | air |  |
| 27 | 49.894 | 6.52 | 1.497 / 81.3 | element 15 |
| 28 | -268.81 | 2 | 1.59551 / 39.2 | element 16 |
| 29 | 77.01 | 41.47 | air |  |
| 30 | -286.4 | 1.5 | 1.53375 / 55.5 | element 17 |
| 31 | 82.792 | 2.19 | air |  |
| 32 | 179.666 | 1.5 | 1.79952 / 42.2 | element 18 |
| 33 | 36.136 | 4.55 | 1.62004 / 36.3 | element 19 |
| 34 | -119.715 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 150 | mm | 0.6 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 150, 300 and 600 are nominal: the calculated ones are up to 1.4 % away,
  while the image distance stays the same at all three positions to 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_2` (calculated 152.117 and 301.412): the reason is given in the
  notes above.
