# Zoom lens, 15 elements, 10.46 to 57.92 mm, f/1.2 to 1.7

- lens: US4763998A/example-9
- source: US4763998A
- example: Numerical Example 9 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.46 to 57.92
- f_number: 1.2 to 1.7
- half_field_deg: 28.15 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 10.46 to 57.92 mm at f/1.2 to 1.7, with a half field of
28.15 to 5.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.46 | 1.2 | 28.15 | 2.816 | 22.888 | 16.549 | 4.025 | 7.369013 |
| 2 | 57.92 | 1.7 | 5.5 | 22.771 | 2.932 | 2.493 | 18.081 | 7.37224 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.89 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 48.64 | 8.2 | 1.51633 / 64.1 | element 2 |
| 3 | -85.44 | 0.15 | air |  |
| 4 | 32.26 | 4.1 | 1.63854 / 55.4 | element 3 |
| 5 | 97.78 | d5 | air |  |
| 6 | -118.54 | 1.2 | 1.7859 / 44.2 | element 4 |
| 7 | 17.62 | 3.8 | air |  |
| 8 | -25.15 | 1.1 | 1.60311 / 60.7 | element 5 |
| 9 | 20.77 | 3.6 | 1.84666 / 23.9 | element 6 |
| 10 | 334.24 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 146.27 | 4.1 | 1.65844 / 50.9 | element 7 |
| 13 | -29.62 | 0.15 | air |  |
| 14 | 35.85 | 6 | 1.65844 / 50.9 | element 8 |
| 15 | -25.88 | 1.3 | 1.84666 / 23.9 | element 9 |
| 16 | -173.81 | d16 | air |  |
| 17 | -19.86 | 1.2 | 1.51633 / 64.1 | element 10 |
| 18 | 117.72 | 7.6 | air |  |
| 19 | 102.99 | 4.6 | 1.65844 / 50.9 | element 11 |
| 20 | -27.17 | 3.08 | air |  |
| 21 | 110.25 | 1.2 | 1.84666 / 23.9 | element 12 |
| 22 | 19.4 | 3.4 | air |  |
| 23 | -1604.82 | 3.4 | 1.62299 / 58.2 | element 13 |
| 24 | -29.39 | 0.15 | air |  |
| 25 | 20.64 | 5.4 | 1.62299 / 58.2 | element 14 |
| 26 | -425.86 | 2 | air |  |
| 27 | infinity | 5.5 | 1.51633 / 64.1 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.46 | mm | 0.0418 | printed | Numerical Example 9 in text.md |
| f_2 | focal length | position 2 | 57.92 | mm | 0.232 | printed | Numerical Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 23: the patent prints 1604.82. With the minus sign the rear group has its printed focal
  length of 22.42 (22.12 without) and the long end its 57.92, so the sign was lost.
- Position 1: the patent prints D5 = 2.1860 and D11 = 16.349. Both pairs of moving spaces must have
  the same sum at both ends: 25.703 and 20.574. With D5 = 2.816 and D11 = 16.549 they do, the focal
  length is 10.461 (10.46 printed), and the image stays in place to 0.003.
- The table was read by an AI from the text of the patent and traced before it was taken.
