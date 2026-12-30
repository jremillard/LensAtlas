# Camera lens, 7 elements, 1 mm, f/1.25

- lens: US6549344B2/table-4
- source: US6549344B2
- example: Table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro focus type wide-angle lens
apparatus using the same". It has 7 elements with spherical surfaces only. The focal length is 1 mm
at f/1.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.435 | 0.23 | 1.7725 / 49.6 | element 1 |
| 2 | 2.032 | 0.47 | air |  |
| 3 | 7.799 | 0.67 | 1.80517 / 25.4 | element 2 |
| 4 | -5.342 | 0.03 | air |  |
| 5 | 1.413 | 0.16 | 1.7725 / 49.6 | element 3 |
| 6 | 0.85 | 0.87 | air |  |
| 7 | infinity | 0.5 | air |  |
| 8 | -1.875 | 0.86 | 1.71299 / 53.8 | element 4 |
| 9 | -1.598 | 0.3 | air |  |
| 10 | infinity | 0.7 | air | stop |
| 11 | -38.308 | 0.2 | 1.80517 / 25.4 | element 5 |
| 12 | 1.621 | 0.9 | 1.71299 / 53.8 | element 6 |
| 13 | -3.191 | 0.03 | air |  |
| 14 | 2.248 | 0.59 | 1.7725 / 49.6 | element 7 |
| 15 | 51.783 | 0 | air |  |
| 16 | infinity | 0.78 | 1.51632 / 64 |  |
| 17 | infinity | 1.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: Table 5 of the patent.
- Stop: the text has an aperture stop between the fourth and fifth lens. Surface 7 is a further stop
  that only cuts rays at the edge of the field.
