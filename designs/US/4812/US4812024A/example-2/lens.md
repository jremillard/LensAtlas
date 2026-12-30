# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9

- lens: US4812024A/example-2
- source: US4812024A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.4 to 1.9
- half_field_deg: 23.8 to 4.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.4 to 1.9, with a half field of 23.8 to 4.55
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 23.8 | 0.1159 | 2.1858 | 0.2165 | 0.8174303 |
| 2 | 5.6 | 1.9 | 4.55 | 2.1439 | 0.2185 | 0.1557 | 0.8199909 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.401 | 0.134 | 1.80518 / 25.4 | element 1 |
| 2 | 3.502 | 0.612 | 1.51633 / 64.1 | element 2 |
| 3 | -7.357 | 0.016 | air |  |
| 4 | 2.552 | 0.397 | 1.60311 / 60.7 | element 3 |
| 5 | 7.038 | d5 | air |  |
| 6 | 10.093 | 0.086 | 1.713 / 53.8 | element 4 |
| 7 | 1.206 | 0.299 | air |  |
| 8 | -1.503 | 0.086 | 1.713 / 53.8 | element 5 |
| 9 | 1.503 | 0.306 | 1.80518 / 25.4 | element 6 |
| 10 | -18.283 | d10 | air |  |
| 11 | -2.722 | 0.096 | 1.713 / 53.8 | element 7 |
| 12 | -68.682 | d12 | air |  |
| 13 | 22.343 | 0.387 | 1.713 / 53.8 | element 8 |
| 14 | -2.035 | 0.107 | air |  |
| 15 | infinity | 0.215 | air | stop |
| 16 | 5.61 | 0.29 | 1.65844 / 50.9 | element 9 |
| 17 | -6.537 | 0.176 | air |  |
| 18 | -2.03 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -5.427 | 0.016 | air |  |
| 20 | 3.119 | 0.268 | 1.63854 / 55.4 | element 11 |
| 21 | -20.632 | 1.397 | air |  |
| 22 | 5.421 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.814 | 0.115 | air |  |
| 24 | 4.701 | 0.311 | 1.51633 / 64.1 | element 13 |
| 25 | -2.435 | 0.016 | air |  |
| 26 | 2.992 | 0.279 | 1.51633 / 64.1 | element 14 |
| 27 | -7.814 | 0.43 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.0224 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length at position 1 is 1.011. The patent prints it without decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
