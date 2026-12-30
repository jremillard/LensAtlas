# Camera lens, 10 elements, 1 mm, f/3.5

- lens: US5949589A/table-3
- source: US5949589A
- example: Table 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus type lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with a half field of 33.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.753 | 0.288 | 1.70154 / 41.2 | element 1 |
| 2 | 8.015 | 0.008 | air |  |
| 3 | 1.52 | 0.175 | 1.76182 / 26.6 | element 2 |
| 4 | 0.96 | 0.238 | air |  |
| 5 | 2.365 | 0.121 | 1.72342 / 38 | element 3 |
| 6 | 0.782 | 0.24 | air |  |
| 7 | 6.459 | 0.102 | 1.72342 / 38 | element 4 |
| 8 | 1.14 | 0.321 | air |  |
| 9 | -221.088 | 0.228 | 1.84666 / 23.8 | element 5 |
| 10 | -2.672 | 0.394 | air |  |
| 11 | 5.771 | 0.863 | 1.48749 / 70.4 | element 6 |
| 12 | -1.236 | 1.568 | air |  |
| 13 | -1.664 | 0.369 | 1.48749 / 70.4 | element 7 |
| 14 | -0.688 | 0.121 | 1.84666 / 23.8 | element 8 |
| 15 | -1.408 | 0.081 | air |  |
| 16 | -61.789 | 0.29 | 1.62299 / 58.1 | element 9 |
| 17 | -1.683 | 0.008 | air |  |
| 18 | 2.911 | 0.208 | 1.62299 / 58.1 | element 10 |
| 19 | 78.015 | 0.693 | air |  |
| 20 | infinity | 1.345 | 1.5168 / 64.2 | plane plate |
| 21 | infinity | -0.0001398057 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_1R | focal length of surfaces 9 and 10 |  | 3.19 | mm | 0.02 | printed | printed ratio to the focal length, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Some decimal points are lost in the text (170154, 0394, 151680). With them put back the focal
  length is 1.001.
- The printed ratio of the focal length of the fifth lens to that of the whole lens, 3.19, follows
  from the table.
- The image lies on the last face of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
