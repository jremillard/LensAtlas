# Zoom lens, 11 elements, 13.93 to 55.25 mm, f/5.6 to 6.3

- lens: US11249290B2/lens-table-1
- source: US11249290B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 13.93 to 55.25
- f_number: 5.6 to 6.3
- half_field_deg: 12.15 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements with spherical surfaces only. The focal length is 13.93 to
55.25 mm at f/5.6 to 6.3, with a half field of 12.15 to 3.11 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 13.93 | 5.6 | 12.15 | 0.78 | 12.12 | 9.8 | 2.4 |
| 2 | 55.25 | 6.3 | 3.11 | 12.15 | 0.75 | 3 | 9.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.782 | 1.32 | 1.60311 / 60.6 | element 1 |
| 2 | 2395.86 | 0.15 | air |  |
| 3 | 11.988 | 0.45 | 1.85478 / 24.8 | element 2 |
| 4 | 8.835 | 1.49 | 1.48749 / 70.2 | element 3 |
| 5 | 18.845 | d5 | air |  |
| 6 | 33.781 | 0.4 | 1.83481 / 42.7 | element 4 |
| 7 | 12.163 | 0.85 | air |  |
| 8 | -12.234 | 0.4 | 1.83481 / 42.7 | element 5 |
| 9 | 15.588 | 1.07 | 1.95906 / 17.5 | element 6 |
| 10 | -311.585 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 23.038 | 2.08 | 1.48749 / 70.2 | element 7 |
| 13 | -4.549 | 0.4 | 1.91082 / 35.3 | element 8 |
| 14 | -8.641 | 1.36 | air |  |
| 15 | 80.454 | 1.3 | 1.48749 / 70.2 | element 9 |
| 16 | -9.027 | d16 | air |  |
| 17 | -9.854 | 0.95 | 1.72825 / 28.5 | element 10 |
| 18 | -6.514 | 1.79 | air |  |
| 19 | -5.228 | 0.4 | 1.7725 / 49.6 | element 11 |
| 20 | -35.753 | d20 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.93 | mm | 0.0557 | printed | lens table of Lens table 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 55.25 | mm | 0.221 | printed | lens table of Lens table 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.23 | mm | 0.0449 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
