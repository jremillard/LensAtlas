# Camera lens, 8 elements, 11.112 mm, f/1.867

- lens: US12164090B2/example-1
- source: US12164090B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 11.112
- f_number: 1.867
- half_field_deg: 38.481
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Tamron Co., Ltd. from the patent "Imaging apparatus and moving body". It has 8
elements with spherical surfaces only. The focal length is 11.112 mm at f/1.867, with a half field
of 38.481 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.481 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d12 | d14 | focal length |
|---|---|---|---|---|
| 1 | infinity | 1.028 | 3.928 | 11.112 |
| 2 | 417.286 | 1.516 | 3.44 | not given |
| 3 | 101.115 | 2.969 | 1.987 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.3156 | 1 | 1.5168 / 64.2 | element 1 |
| 2 | 9.6236 | 10.483 | air |  |
| 3 | 16.2366 | 2.87 | 1.7433 / 49.22 | element 2 |
| 4 | -33.0454 | 0.165 | air |  |
| 5 | 8.4613 | 0.8 | 1.48749 / 70.44 | element 3 |
| 6 | 6.0832 | 3.58 | air |  |
| 7 | infinity | 3.15 | air | stop |
| 8 | -6.6339 | 0.6 | 1.6727 / 32.17 | element 4 |
| 9 | 19.9164 | 3.197 | 1.6968 / 55.46 | element 5 |
| 10 | -9.2868 | 0.1 | air |  |
| 11 | 66.575 | 1.91 | 1.83481 / 42.72 | element 6 |
| 12 | -24.9888 | d12 | air |  |
| 13 | 21.5424 | 0.593 | 1.85451 / 25.15 | element 7 |
| 14 | 11.5208 | d14 | air |  |
| 15 | 19.5637 | 3.03 | 1.72916 / 54.67 | element 8 |
| 16 | -58.011 | 9.054 | air |  |
| 17 | infinity | 2 | 1.5168 / 64.2 | plate |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.112 | mm | 0.0444 | printed | tables 1 to 3 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
