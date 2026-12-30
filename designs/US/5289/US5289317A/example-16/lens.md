# Zoom lens, 10 elements, 36.2 to 130.52 mm, f/3.6 to 8.1

- lens: US5289317A/example-16
- source: US5289317A
- example: Example 16, in text.md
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
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.2 to 130.52 mm at f/3.6 to 8.1, with a half field of
30.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | 30.85 | 24.24 | 12.41 | 11.01542 |
| 2 | 76.18 | not given | not given | 8.95 | 3.64 | 42.61416 |
| 3 | 130.52 | 8.1 | 9.4 | 0.99 | 0.48 | 80.05319 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.07 | 1.75 | 1.7725 / 49.6 |  |
| 2 | 24.99 | 1.97 | air |  |
| 3 | 27.34 | 4.98 | 1.68893 / 31.1 |  |
| 4 | 235.34 | d4 | air |  |
| 5 | 36.39 | 2.94 | 1.51633 / 64.1 |  |
| 6 | -114.42 | 0.2 | air |  |
| 7 | 29.41 | 5.48 | 1.58267 / 46.4 |  |
| 8 | -25.99 | 1.6 | 1.84666 / 23.9 |  |
| 9 | 279.52 | 5.82 | air |  |
| 10 | infinity | 1.15 | air | stop |
| 11 | 59.15 | 1.33 | 1.834 / 37.2 |  |
| 12 | 24.49 | 0.76 | air |  |
| 13 | 51.41 | 2.45 | 1.68893 / 31.1 |  |
| 14 | -45.44 | d14 | air |  |
| 15 | 57.07 | 3.43 | 1.59551 / 39.2 |  |
| 16 | -36.03 | 0.12 | air |  |
| 17 | 376.81 | 1.3 | 1.834 / 37.2 |  |
| 18 | 35.32 | 5.3 | air |  |
| 19 | -14.65 | 1.5 | 1.60311 / 60.7 |  |
| 20 | -84.79 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table |
| f_2 | focal length | position 2 | 76.18 | mm | 0.305 | printed | table |
| f_3 | focal length | position 3 | 130.52 | mm | 0.522 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number as "1:36" without its decimal point; it is read as 3.6, as in the
  neighboring examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
