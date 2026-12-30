# Zoom lens, 10 elements, 36.22 to 101.85 mm, f/2.9 to 6.8

- lens: US5289317A/example-9
- source: US5289317A
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.85
- f_number: 2.9 to 6.8
- half_field_deg: 30.85 to 11.995
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.22 to 101.85 mm at f/2.9 to 6.8, with a half field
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
| 1 | 36.22 | 2.9 | 30.85 | 19.34 | 8.49 | 11.35585 |
| 2 | 62.53 | not given | not given | 9.26 | 2.98 | 33.10275 |
| 3 | 101.85 | 6.8 | 11.995 | 0.89 | 0.86 | 59.58138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.15 | 1.7 | 1.6968 / 55.5 |  |
| 2 | 24.07 | 2.44 | air |  |
| 3 | 28.01 | 4.1 | 1.68893 / 31.1 |  |
| 4 | 166.66 | d4 | air |  |
| 5 | 46.03 | 3.25 | 1.48749 / 70.2 |  |
| 6 | -53.87 | 0.2 | air |  |
| 7 | 22.75 | 5.97 | 1.58267 / 46.4 |  |
| 8 | -22.75 | 1.98 | 1.84666 / 23.9 |  |
| 9 | 93.76 | 1.48 | air |  |
| 10 | infinity | 3.1 | air | stop |
| 11 | 45.81 | 1.23 | 1.834 / 37.2 |  |
| 12 | 22.25 | 1.13 | air |  |
| 13 | 60.32 | 3.5 | 1.68893 / 31.1 |  |
| 14 | -31.53 | d14 | air |  |
| 15 | 283.83 | 3.69 | 1.62004 / 36.3 |  |
| 16 | -24.21 | 2.33 | air |  |
| 17 | -20.32 | 1.2 | 1.744 / 44.8 |  |
| 18 | 68.93 | 4.47 | air |  |
| 19 | -18.45 | 1.5 | 1.62299 / 58.1 |  |
| 20 | -31.43 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table |
| f_2 | focal length | position 2 | 62.53 | mm | 0.25 | printed | table |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number as "1:29" without its decimal point; it is read as 2.9, as in the
  neighboring examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
