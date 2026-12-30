# Zoom lens, 11 elements, 29 to 130 mm, f/3.5 to 8

- lens: US5289317A/example-23
- source: US5289317A
- example: Example 23, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 130
- f_number: 3.5 to 8
- half_field_deg: 36.7 to 9.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 29 to 130 mm at f/3.5 to 8, with a half field of 36.7
to 9.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/8
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 36.7 | 27.49 | 11.81 | 5.7 |
| 2 | 65 | not given | not given | 7.52 | 6.86 | 29.35 |
| 3 | 130 | 8 | 9.45 | 0.96 | 1.16 | 78.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.07 | 1.5 | 1.883 / 40.8 |  |
| 2 | 29.44 | 1 | air |  |
| 3 | 31.42 | 4 | 1.75604 / 25 |  |
| 4 | 357.03 | d4 | air |  |
| 5 | 39672.43 | 2.6 | 1.497 / 81.6 |  |
| 6 | -47.44 | 0.16 | air |  |
| 7 | 36.47 | 3.06 | 1.51742 / 52.4 |  |
| 8 | -44.83 | 1.02 | 1.84666 / 23.9 |  |
| 9 | -296.19 | 0.15 | air |  |
| 10 | 14.08 | 3.6 | 1.617 / 62.8 |  |
| 11 | 59.97 | 2.5 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | -162.46 | 2.04 | 1.834 / 37.2 |  |
| 14 | 13.69 | 1.22 | air |  |
| 15 | 27.89 | 2.6 | 1.62045 / 38.1 |  |
| 16 | -33.64 | d16 | air |  |
| 17 | -47.63 | 3 | 1.5927 / 35.3 |  |
| 18 | -18.09 | 2.44 | air |  |
| 19 | -17.4 | 1.2 | 1.72916 / 54.7 |  |
| 20 | -62.93 | 4.33 | air |  |
| 21 | -16.74 | 1.2 | 1.48749 / 70.2 |  |
| 22 | -36.6 | d22 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.5 | printed | table |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | table |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first focal length is printed as 29, a rounded number: the lens gives 29.17. The other focal
  lengths (65.03, 130.06) and the back distances (5.68, 29.29, 77.95; printed 5.7, 29.35, 78.05)
  agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
