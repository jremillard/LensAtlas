# Zoom lens, 19 elements, 150 to 600 mm, f/5.6

- lens: US4110006A/example-4
- source: US4110006A
- example: Example 4 in text.md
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
| 1 | 150 | 1.626 | 42.023 | 115.327 | 120.0503 |
| 2 | 300 | 99.837 | 29.719 | 29.419 | 120.0518 |
| 3 | 600 | 149.645 | 5.242 | 4.089 | 120.0509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 344.101 | 8.34 | 1.48749 / 70.1 | element 1 |
| 2 | -621.384 | 0.2 | air |  |
| 3 | 145.355 | 8.16 | 1.48749 / 70.1 | element 2 |
| 4 | 399.767 | 27.966 | air |  |
| 5 | 1756.358 | 4.61 | 1.7725 / 49.7 | element 3 |
| 6 | 237.941 | 4.488 | air |  |
| 7 | 470.798 | 4.49 | 1.8061 / 40.9 | element 4 |
| 8 | 181.34 | 40.03 | air |  |
| 9 | 316.069 | 8.15 | 1.43387 / 95.1 | element 5 |
| 10 | -354.921 | 0.15 | air |  |
| 11 | 145.135 | 7.07 | 1.43387 / 95.1 | element 6 |
| 12 | 465.758 | 3 | air |  |
| 13 | 714.028 | 3.9 | 1.51633 / 64.1 | element 7 |
| 14 | 336.552 | d14 | air |  |
| 15 | -726.82 | 1.5 | 1.6425 / 58.4 | element 8 |
| 16 | 60.424 | 8.15 | air |  |
| 17 | -64.422 | 1.5 | 1.6425 / 58.4 | element 9 |
| 18 | 64.422 | 4.05 | 1.80518 / 25.4 | element 10 |
| 19 | 2507.38 | d19 | air |  |
| 20 | 531.67 | 4.45 | 1.60311 / 60.7 | element 11 |
| 21 | -75.621 | 2 | air |  |
| 22 | 122.73 | 5.3 | 1.48749 / 70.1 | element 12 |
| 23 | -78.164 | 1.5 | 1.834 / 37.2 | element 13 |
| 24 | infinity | d24 | air |  |
| 25 | 158.76 | 3.35 | 1.48749 / 70.1 | element 14 |
| 26 | -297.27 | 0.4 | air |  |
| 27 | 50 | 6.5 | 1.497 / 81.3 | element 15 |
| 28 | -330 | 2 | 1.59551 / 39.2 | element 16 |
| 29 | 75.621 | 43.2 | air |  |
| 30 | -256.47 | 1.5 | 1.53375 / 55.5 | element 17 |
| 31 | 88.509 | 2.15 | air |  |
| 32 | 181.98 | 1.5 | 1.79952 / 42.2 | element 18 |
| 33 | 35.701 | 4.9 | 1.62004 / 36.3 | element 19 |
| 34 | -121.94 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 150 | mm | 0.6 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 150, 300 and 600 are nominal: the calculated ones are up to 1.4 % away,
  while the image distance stays the same at all three positions to 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_3` (calculated 151.759 and 595.465): the reason is given in the
  notes above.
