# Zoom lens, 10 elements, 36.22 to 101.94 mm, f/2.9 to 6.8

- lens: US5289317A/example-10
- source: US5289317A
- example: Example 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.94
- f_number: 2.9 to 6.8
- half_field_deg: 30.85 to 11.995
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.22 to 101.94 mm at f/2.9 to 6.8, with a half field
of 30.85 to 11.995 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/7
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 2.9 | 30.85 | 19.2 | 8.2 | 11.40607 |
| 2 | 62.53 | not given | not given | 9.11 | 2.66 | 33.26047 |
| 3 | 101.94 | 6.8 | 11.995 | 0.74 | 0.69 | 59.67562 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.18 | 1.7 | 1.6968 / 55.5 |  |
| 2 | 24.36 | 2.88 | air |  |
| 3 | 29 | 3.76 | 1.68893 / 31.1 |  |
| 4 | 127.96 | d4 | air |  |
| 5 | 48.25 | 2.98 | 1.51633 / 64.1 |  |
| 6 | -60.51 | 0.2 | air |  |
| 7 | 22.94 | 6.8 | 1.58267 / 46.4 |  |
| 8 | -23.54 | 2.09 | 1.84666 / 23.9 |  |
| 9 | 117.47 | 1.57 | air |  |
| 10 | infinity | 2.63 | air | stop |
| 11 | 44.19 | 1.2 | 1.834 / 37.2 |  |
| 12 | 20.7 | 1.42 | air |  |
| 13 | 50.37 | 3.79 | 1.64769 / 33.8 |  |
| 14 | -31.99 | d14 | air |  |
| 15 | 246.66 | 3.72 | 1.62004 / 36.3 |  |
| 16 | -24.28 | 2.08 | air |  |
| 17 | -22.3 | 1.2 | 1.744 / 44.8 |  |
| 18 | 69.07 | 4.94 | air |  |
| 19 | -16.6 | 1.5 | 1.62299 / 58.1 |  |
| 20 | -28.5 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table |
| f_2 | focal length | position 2 | 62.53 | mm | 0.25 | printed | table |
| f_3 | focal length | position 3 | 101.94 | mm | 0.408 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number as "1:29" without its decimal point; it is read as 2.9, as in the
  neighboring examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
