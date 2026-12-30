# Zoom lens, 9 elements, 28.8 to 81.6 mm, f/3.5 to 8.24

- lens: US5289317A/example-22
- source: US5289317A
- example: Example 22, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 81.6
- f_number: 3.5 to 8.24
- half_field_deg: 36.9 to 14.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 28.8 to 81.6 mm at f/3.5 to 8.24, with a half field of
36.9 to 14.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 36.9 | 15.45 | 12.4 | 7.597257 |
| 2 | 51.8 | not given | not given | 8.95 | 3.9 | 30.92904 |
| 3 | 81.6 | 8.24 | 14.85 | 1 | 2.4 | 50.58028 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.43 | 1.5 | 1.7725 / 49.6 |  |
| 2 | 18.05 | 1.93 | air |  |
| 3 | 20.71 | 5.55 | 1.68893 / 31.1 |  |
| 4 | 182.502 | d4 | air |  |
| 5 | 26.29 | 3.33 | 1.51633 / 64.1 |  |
| 6 | -92.39 | 0.15 | air |  |
| 7 | 18.73 | 2.97 | 1.62299 / 58.1 |  |
| 8 | -371.8 | 0.59 | air |  |
| 9 | -40.09 | 5 | 1.84666 / 23.9 |  |
| 10 | 18.27 | 0.5 | air |  |
| 11 | 39.9 | 2.98 | 1.69895 / 30.1 |  |
| 12 | -22.96 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -130.84 | 4.9 | 1.64769 / 33.8 |  |
| 15 | -17.58 | 1.56 | air |  |
| 16 | -15.45 | 1.2 | 1.71299 / 53.8 |  |
| 17 | -33.88 | 1.49 | air |  |
| 18 | -21.19 | 1.4 | 1.7725 / 49.6 |  |
| 19 | 203.49 | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | table |
| f_2 | focal length | position 2 | 51.8 | mm | 0.207 | printed | table |
| f_3 | focal length | position 3 | 81.6 | mm | 0.326 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 2 is printed 1.05, which cannot be. With 18.05 the three printed focal
  lengths come out (28.80, 51.88, 81.73).
- The table was read by an AI from the text of the patent and traced before it was taken.
