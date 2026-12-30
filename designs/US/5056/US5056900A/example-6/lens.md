# Zoom lens, 14 elements, 1 to 5.7 mm, f/2 to 2.78

- lens: US5056900A/example-6
- source: US5056900A
- example: Example 6 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.78
- half_field_deg: 20.6 to 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.7 mm at f/2 to 2.78, with a half field of 20.6 to 3.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 20.6 | 0.11 | 1.83 | 0.17 | 0.9535764 |
| 2 | 2.85 | not given | not given | 1.3 | 0.39 | 0.42 | 0.9460344 |
| 3 | 5.7 | 2.78 | 3.8 | 1.78 | 0.25 | 0.09 | 0.941748 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.579 | 0.105 | 1.80518 / 25.4 | element 1 |
| 2 | 2.666 | 0.414 | 1.51633 / 64.1 | element 2 |
| 3 | -5.535 | 0.017 | air |  |
| 4 | 2.095 | 0.229 | 1.58913 / 61.2 | element 3 |
| 5 | 4.923 | d5 | air |  |
| 6 | 7.214 | 0.07 | 1.6968 / 55.5 | element 4 |
| 7 | 1.065 | 0.199 | air |  |
| 8 | -1.246 | 0.07 | 1.6968 / 55.5 | element 5 |
| 9 | 1.246 | 0.194 | 1.84666 / 23.9 | element 6 |
| 10 | 10.902 | d10 | air |  |
| 11 | -2.16 | 0.07 | 1.6968 / 55.5 | element 7 |
| 12 | -42.541 | d12 | air |  |
| 13 | 8.949 | 0.256 | 1.6968 / 55.5 | element 8 |
| 14 | -1.821 | 0.291 | air |  |
| 15 | infinity | 0.159 | air | stop |
| 16 | 2.592 | 0.282 | 1.58913 / 61.2 | element 9 |
| 17 | -3.507 | 0.078 | air |  |
| 18 | -1.703 | 0.088 | 1.80518 / 25.4 | element 10 |
| 19 | -96.552 | 0.013 | air |  |
| 20 | 1.883 | 0.264 | 1.54814 / 45.8 | element 11 |
| 21 | -7.206 | 0.896 | air |  |
| 22 | 1.458 | 0.07 | 1.834 / 37.2 | element 12 |
| 23 | 0.954 | 0.07 | air |  |
| 24 | 2.022 | 0.22 | 1.51823 / 59 | element 13 |
| 25 | -2.496 | 0.441 | air |  |
| 26 | infinity | 0.485 | 1.51633 / 64.1 | element 14 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.008 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.008 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given for a focal length of 1 mm at the wide end.
- The text prints F-number and field for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
