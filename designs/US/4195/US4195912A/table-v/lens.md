# Zoom lens, 7 elements, 1 to 1.664 mm, f/3.5 to 4.5

- lens: US4195912A/table-v
- source: US4195912A
- example: TABLE V in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.664
- f_number: 3.5 to 4.5
- half_field_deg: 27 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 1 to 1.664 mm at f/3.5 to 4.5, with a half field
of 27 to 16.5 degrees. The table gives 2 positions.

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
| 1 | 1 | 3.5 | 27 | 0.9553 | 1.1154 |
| 2 | 1.664 | 4.5 | 16.5 | 0.02335 | 1.4635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.38718 | 0.0375 | 1.76182 / 26.5 | element 1 |
| 2 | 0.63783 | 0.1464 | air |  |
| 3 | 29.2632 | 0.0375 | 1.62041 / 60.3 | element 2 |
| 4 | 1.39693 | 0.0047 | air |  |
| 5 | 0.86101 | 0.1406 | 1.80518 / 25.5 | element 3 |
| 6 | 8.80946 | d6 | air |  |
| 7 | 0.86959 | 0.0703 | 1.6935 / 53.4 | element 4 |
| 8 | -7.93387 | 0.0047 | air |  |
| 9 | 0.58749 | 0.0656 | 1.6935 / 53.4 | element 5 |
| 10 | 1.81402 | 0.1326 | air |  |
| 11 | -2.42907 | 0.0656 | 1.80518 / 25.5 | element 6 |
| 12 | 0.47918 | 0.1125 | air |  |
| 13 | -182.0764 | 0.0894 | 1.59551 / 39.2 | element 7 |
| 14 | -0.68097 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE V in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.1154 | mm | 0.003 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 1.664 | mm | 0.00666 | printed | TABLE V in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.4635 | mm | 0.003 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
