# Zoom lens, 15 elements, 1 to 7.61 mm, f/1.45 to 1.97

- lens: US4763998A/example-17
- source: US4763998A
- example: Numerical Example 17 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.61
- f_number: 1.45 to 1.97
- half_field_deg: 25.7 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 1 to 7.61 mm at f/1.45 to 1.97, with a half field of
25.7 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 25.7 | 0.1087 | 4.6037 | 0.4469 | 0.5898587 |
| 2 | 2.48 | not given | not given | 1.3979 | 2.7635 | 0.998 | 0.5933976 |
| 3 | 7.61 | 1.97 | 3.6 | 2.2957 | 0.8401 | 2.0235 | 0.568365 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4913 | 0.2063 | 1.80518 / 25.4 | element 1 |
| 2 | 3.5392 | 0.6876 | 1.60311 / 60.7 | element 2 |
| 3 | -347.8193 | 0.0129 | air |  |
| 4 | 3.969 | 0.5501 | 1.6968 / 55.5 | element 3 |
| 5 | 35.4997 | d5 | air |  |
| 6 | 24.8261 | 0.0945 | 1.7725 / 49.6 | element 4 |
| 7 | 1.7915 | 0.4003 | air |  |
| 8 | -2.4276 | 0.0859 | 1.7725 / 49.6 | element 5 |
| 9 | 1.6691 | 0.3868 | 1.84666 / 23.9 | element 6 |
| 10 | 8.8759 | d10 | air |  |
| 11 | 29.253 | 0.1203 | 1.84666 / 23.9 | element 7 |
| 12 | 3.2585 | 0.7735 | 1.6935 / 53.2 | element 8 |
| 13 | -3.259 | 0.0129 | air |  |
| 14 | 3.4123 | 0.4297 | 1.7725 / 49.6 | element 9 |
| 15 | 142.4386 | d15 | air |  |
| 16 | infinity | 0.34 | air | stop |
| 17 | -2.2712 | 0.1031 | 1.6968 / 55.5 | element 10 |
| 18 | 117.67 | 0.4788 | air |  |
| 19 | -5.0501 | 0.3868 | 1.68893 / 31.1 | element 11 |
| 20 | -2.1241 | 1.2921 | air |  |
| 21 | -12.0468 | 0.0859 | 1.84666 / 23.9 | element 12 |
| 22 | 2.0094 | 0.0452 | air |  |
| 23 | 3.4921 | 0.3438 | 1.48749 / 70.2 | element 13 |
| 24 | -1.8264 | 0.0129 | air |  |
| 25 | 1.8865 | 0.3868 | 1.48749 / 70.2 | element 14 |
| 26 | -17.7691 | 0.4297 | air |  |
| 27 | infinity | 0.5157 | 1.51633 / 64.1 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.2 | printed | Numerical Example 17 in text.md |
| f_2 | focal length | position 2 | 2.48 | mm | 0.2 | printed | Numerical Example 17 in text.md |
| f_3 | focal length | position 3 | 7.61 | mm | 0.2 | printed | Numerical Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the spaces are up to 2.5 % longer or shorter than the printed
  ones, although every group has its printed focal length and the image stays in its place within 1
  % of the short focal length. The spaces are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
