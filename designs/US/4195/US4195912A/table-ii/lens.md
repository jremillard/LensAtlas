# Zoom lens, 7 elements, 1 to 1.663 mm, f/3.5 to 4.5

- lens: US4195912A/table-ii
- source: US4195912A
- example: TABLE II in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.663
- f_number: 3.5 to 4.5
- half_field_deg: 26 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 1 to 1.663 mm at f/3.5 to 4.5, with a half field
of 26 to 16.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 26 | 0.92311 | 1.0785 |
| 2 | 1.663 | 4.5 | 16.5 | 0.02373 | 1.4191 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8088 | 0.0365 | 1.68893 / 31.1 | element 1 |
| 2 | 0.58955 | 0.1415 | air |  |
| 3 | 12.6753 | 0.0274 | 1.62299 / 58.1 | element 2 |
| 4 | 1.00509 | 0.0046 | air |  |
| 5 | 0.73126 | 0.146 | 1.68893 / 31.1 | element 3 |
| 6 | -76.0507 | d6 | air |  |
| 7 | 0.64269 | 0.0685 | 1.6968 / 55.6 | element 4 |
| 8 | 5.24504 | 0.0046 | air |  |
| 9 | 0.47139 | 0.0639 | 1.6779 / 55.5 | element 5 |
| 10 | 0.98131 | 0.1264 | air |  |
| 11 | 11.4077 | 0.0274 | 1.80518 / 25.5 | element 6 |
| 12 | 0.36622 | 0.1052 | air |  |
| 13 | 1.43044 | 0.12 | 1.6668 / 33.1 | element 7 |
| 14 | -1.43044 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.0785 | mm | 0.003 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 1.663 | mm | 0.00665 | printed | TABLE II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.4191 | mm | 0.003 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed as 76.0507. Used here: -76.0507, as in the claims. With the
  minus sign both focal lengths and both image distances fit within 0.05 %; without it they are up
  to 4 % off.
- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
