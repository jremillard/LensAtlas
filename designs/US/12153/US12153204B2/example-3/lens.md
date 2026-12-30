# Endoscope objective, 7 elements, 1 to 0.987 mm, f/9 to 11.5

- lens: US12153204B2/example-3
- source: US12153204B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.987
- f_number: 9 to 11.5
- half_field_deg: 66.4 to 66.55
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 to 0.987 mm at f/9
to 11.5, with a half field of 66.4 to 66.55 degrees. A lens group inside moves to focus from far to
near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 9 | 66.4 | 9.909 | 0.635 | 0.397 |
| 2 | 0.987 | 11.5 | 66.55 | 3.963 | 0.507 | 0.525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.727 | 0.347 | 1.883 / 40.8 | element 1 |
| 2 | 1.531 | 0.702 | air |  |
| 3 | 6.02 | 0.347 | 1.90366 / 31.3 | element 2 |
| 4 | 1.511 | 0.451 | air |  |
| 5 | -27.8141 | 0.472 | 1.83481 / 42.7 | element 3 |
| 6 | 2.6494 | 1.382 | 1.69895 / 30.1 | element 4 |
| 7 | -2.227 | 1.317 | air |  |
| 8 | infinity | 0.27 | air | stop |
| 9 | -2.433 | 0.75 | 1.497 / 81.5 | element 5 |
| 10 | -1.236 | d10 | air |  |
| 11 | 24.4857 | 0.91 | 1.53775 / 74.7 | element 6 |
| 12 | -1.265 | 0.396 | 1.89286 / 20.4 | element 7 |
| 13 | -2.1036 | d13 | air |  |
| 14 | infinity | 3.171 | 1.5592 / 53.9 | plane plate |
| 15 | infinity | 0.297 | 1.51633 / 64.1 | plane plate |
| 16 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 0.987 | mm | 0.004 | printed | Table 8 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.05 | mm | 0.015 | printed | Table 7 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.05 | mm | 0.015 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first position is focused on the farthest point, the second on the nearest point.
- Half image height as printed: 1.36 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
