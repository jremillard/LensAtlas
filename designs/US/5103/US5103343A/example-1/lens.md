# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.2

- lens: US5103343A/example-1
- source: US5103343A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 2.5 to 2.2
- half_field_deg: 21.2 to 7.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification lens of rear focus
type". It has 10 elements with spherical surfaces only. The focal length is 10.3 to 29.1 mm at f/2.5
to 2.2, with a half field of 21.2 to 7.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.5 | 21.2 | 0.79 | 11.05 | 1.67 | 2.8 | 4.379058 |
| 2 | 22.08 | not given | not given | 6.84 | 5 | 0.72 | 3.75 | 4.380706 |
| 3 | 29.1 | 2.2 | 7.85 | 10.54 | 1.3 | 3.87 | 0.6 | 4.380545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.819 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 17.295 | 3.8 | 1.60311 / 60.7 | element 2 |
| 3 | 73.356 | 0.15 | air |  |
| 4 | 20.759 | 2.8 | 1.7725 / 49.6 | element 3 |
| 5 | 55.2 | d5 | air |  |
| 6 | 1809.437 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 7.259 | 2.16 | air |  |
| 8 | -72.686 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | 32.827 | 0.15 | air |  |
| 10 | 11.764 | 1.9 | 1.84666 / 23.9 | element 6 |
| 11 | 20.831 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 67.738 | 2 | 1.834 / 37.2 | element 7 |
| 14 | -19.127 | 0.15 | air |  |
| 15 | 6.988 | 2.5 | 1.62299 / 58.1 | element 8 |
| 16 | 69.322 | 0.25 | air |  |
| 17 | -77.585 | 2.6 | 1.84666 / 23.9 | element 9 |
| 18 | 6.264 | 1.95 | air |  |
| 19 | 16.826 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -23.952 | d20 | air |  |
| 21 | infinity | 6 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.36 | mm | 0.0174 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 22.08 | mm | 0.0883 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.36 | mm | 0.0174 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.36 | mm | 0.0174 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 4.37906),
  `bf_2` (calculated 4.38071), `bf_3` (calculated 4.38055). The patent means something else, or the
  number was misread.
