# Camera lens, 6 elements, 6.1 mm, f/1.6

- lens: US11550124B2/table-3
- source: US11550124B2
- example: Table 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 1.6
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Camera lens including six
lenses of −++−++ refractive powers, camera module and vehicle". It has 6 elements. The focal length
is 6.1 mm at f/1.6, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 37.8 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.164 | 1 | 1.52 / 64.2 | element 1 |
| 2 | 4.587 | 2 | air |  |
| 3 | 11.844 | 1.58 | 1.90 / 31.3 | element 2 |
| 4 | -20.597 | 0.1 | air |  |
| 5 | 7.568 | 2.36 | 1.83 / 42.7 | element 3 |
| 6 | 7.172 | 0.9 | air |  |
| 7 | -38.734 | 0.5 | 1.92 / 20.9 | element 4 |
| 8 | 5.774 | 2.8 | 1.60 / 65.5 | element 5 |
| 9 | -5.519 | 0.1 | air |  |
| 10 | 7.688 | 3.08 | 1.83 / 37.2 | element 6 |
| 11 | 17.384 | 0.7 | air |  |
| 12 | infinity | 0.55 | 1.517 / 64.21 | filter or cover glass |
| 13 | infinity | 3.82 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.21 | filter or cover glass |
| 15 | infinity | 0.24607 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.125 for the last distance. There the rays do not meet: they come together
  0.2461 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  6.157 mm and the rays meet; with the printed ones it is 6.159 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
