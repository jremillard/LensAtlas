# Wide-angle lens, 10 elements, 2.85 mm, f/2.25

- lens: US6181483B1/example-1
- source: US6181483B1
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens with long back
focus". It has 10 elements with spherical surfaces only. The focal length is 2.85 mm at f/2.25, with
a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.09 | 1.2 | 1.72342 / 38 | element 1 |
| 2 | 9.143 | 4.07 | air |  |
| 3 | 79.407 | 1 | 1.66672 / 48.3 | element 2 |
| 4 | 10.81 | 5.75 | air |  |
| 5 | 28.34 | 3.68 | 1.80518 / 25.4 | element 3 |
| 6 | -19.276 | 0.1 | air |  |
| 7 | 46.052 | 1 | 1.835 / 43 | element 4 |
| 8 | 7.711 | 11.29 | air |  |
| 9 | 49.022 | 1 | 1.84666 / 23.9 | element 5 |
| 10 | -80.529 | 3.65 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | -43.25 | 1.19 | 1.835 / 43 | element 6 |
| 13 | 8.04 | 0.95 | air |  |
| 14 | 11.367 | 3.32 | 1.69895 / 30.1 | element 7 |
| 15 | -12.899 | 1.82 | air |  |
| 16 | 66.169 | 1 | 1.84666 / 23.9 | element 8 |
| 17 | 7.424 | 3.14 | 1.48749 / 70.2 | element 9 |
| 18 | -16.969 | 0.1 | air |  |
| 19 | 27.316 | 4.73 | 1.5168 / 64.2 | element 10 |
| 20 | -10.076 | 4.74 | air |  |
| 21 | infinity | 12.8 | 1.70154 / 41.1 |  |
| 22 | infinity | 3.55 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.007864 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The printed ratios fit: Bf/f = 5.1 (the way from surface 20 to the image, with the glass blocks as
  air) and f/fG1 = -0.14 for the front group.
