# Zoom lens, 10 elements, 39 to 103.42 mm, f/3.5 to 8.2

- lens: US5815320A/example-11
- source: US5815320A
- example: Example 11 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 103.42
- f_number: 3.5 to 8.2
- half_field_deg: 29 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 39 to 103.42 mm at f/3.5 to 8.2, with a half field of 29 to 11.8
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d8 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.5 | 29 | 3 | 2.5 | 2.98 | 11.82 | 7.220561 |
| 2 | 103.42 | 8.2 | 11.8 | 11.64 | 4.65 | 0.84 | 0.72 | 56.12712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.66 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 57.57 | 1 | air |  |
| 3 | 22.81 | 2 | 1.48749 / 70.2 | element 2 |
| 4 | 90.45 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -13.55 | 1 | 1.51633 / 64.2 | element 3 |
| 7 | 10.22 | 4.52 | 1.58267 / 46.4 | element 4 |
| 8 | -19.87 | d8 | air |  |
| 9 | -80.16 | 1.5 | 1.51633 / 64.2 | element 5 |
| 10 | -37.21 | 0.12 | air |  |
| 11 | 55.02 | 4.4 | 1.51633 / 64.2 | element 6 |
| 12 | -10.11 | 1.1 | 1.84666 / 23.9 | element 7 |
| 13 | -19.58 | d13 | air |  |
| 14 | -45.42 | 3 | 1.84666 / 23.8 | element 8 |
| 15 | -19.03 | 0.12 | air |  |
| 16 | -26.61 | 1.2 | 1.6968 / 55.5 | element 9 |
| 17 | 181.75 | 5.5 | air |  |
| 18 | -14.54 | 1.5 | 1.713 / 53.8 | element 10 |
| 19 | -55.95 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 103.42 | mm | 0.414 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the minus signs of the radii 12, 13, 14, 15, 16 and 18, and a zero in radius 15
  (printed 19.3, all others have two decimals). With -10.11, -19.58, -45.42, -19.03, -26.61 and
  -14.54 both focal lengths follow within 0.3 %, and the printed ratios f1/fT = 0.96 and f2,3/fT =
  0.31 too.
- The variable spaces are called D4, D6, D9 and D14 in the text; they are D4, D5, D8 and D13.
- The table was read by an AI from the text of the patent and traced before it was taken.
