# Zoom projection lens, 15 elements, 84 to 151 mm, f/2.71

- lens: US5526186A/table-2
- source: US5526186A
- example: Table 2 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 84 to 151
- f_number: 2.71
- half_field_deg: 11.5 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Nikon Corporation with thick lenses for a bright picture. It has 15
elements in five groups; for focusing the front group moves. The table gives two screen distances
with three settings each.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 85.802 | 9073.3 | 2.71 | 11.5 | 0.743 | 26.245 | 4.608 | 166.9937 |
| 2 | 112.78 | 9073.3 | 2.71 | not given | 13.738 | 16.791 | 1.067 | 166.9969 |
| 3 | 155.35 | 9073.3 | 2.71 | 6.4 | 25.152 | 1.86 | 4.584 | 167.0075 |
| 4 | 87.669 | 4546.1 | 2.71 | 11.5 | 2.248 | 26.245 | 4.608 | 166.9962 |
| 5 | 115.68 | 4546.1 | 2.71 | not given | 15.244 | 16.791 | 1.067 | 167.0003 |
| 6 | 159.99 | 4546.1 | 2.71 | 6.4 | 26.658 | 1.86 | 4.584 | 167.0139 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.3373 | 3 | 1.84666 / 23.83 | element 1 |
| 2 | 81.7 | 14.8 | 1.62041 / 60.35 | element 2 |
| 3 | 603.5928 | 0.1 | air |  |
| 4 | 75.8233 | 12.2 | 1.62041 / 60.35 | element 3 |
| 5 | 333.569 | d5 | air |  |
| 6 | 105.4418 | 1.7 | 1.835 / 42.97 | element 4 |
| 7 | 33.4735 | 15 | air |  |
| 8 | -202.8521 | 1.7 | 1.7725 / 49.61 | element 5 |
| 9 | 69.5142 | 0.1 | air |  |
| 10 | 53.5379 | 8.5 | 1.80518 / 25.46 | element 6 |
| 11 | 13275.244 | 5.85 | air |  |
| 12 | -54.7758 | 2 | 1.7725 / 49.61 | element 7 |
| 13 | -230.5387 | 4.5 | 1.80518 / 25.46 | element 8 |
| 14 | -98.9369 | d14 | air |  |
| 15 | 222.4063 | 2 | 1.835 / 42.97 | element 9 |
| 16 | 74.4122 | 2.5 | air |  |
| 17 | 90.0707 | 8.3 | 1.8061 / 33.27 | element 10 |
| 18 | -138.7028 | d18 | air |  |
| 19 | infinity | 30.3 | air | stop |
| 20 | 269.7197 | 6.7 | 1.835 / 42.97 | element 11 |
| 21 | -128.4455 | 1.8 | air |  |
| 22 | -110.7413 | 2 | 1.84666 / 23.83 | element 12 |
| 23 | 87.3927 | 20.756 | air |  |
| 24 | infinity | 27 | air |  |
| 25 | 566.1143 | 22.7 | 1.56907 / 71.31 | element 13 |
| 26 | -89.764 | 1 | air |  |
| 27 | 188.3134 | 5 | 1.835 / 42.97 | element 14 |
| 28 | 89.1702 | 27.7 | 1.56907 / 71.31 | element 15 |
| 29 | -263.257 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface | position 1 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |
| image_2 | image distance from the last surface | position 2 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |
| image_3 | image distance from the last surface | position 3 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |
| image_4 | image distance from the last surface | position 4 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |
| image_5 | image distance from the last surface | position 5 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |
| image_6 | image distance from the last surface | position 6 | 166.992 | mm | 0.03 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the film. Positions 1 to 3 are the settings 84, 110 and 151 mm
  for a screen at 9073.3 mm, positions 4 to 6 the same for a screen at 4546.1 mm. These printed
  focal lengths are those for a distant screen; for the near screen the front group is moved and the
  focal length is 2 to 6 % longer, as the table here shows.
- The printed image distance comes out at all six positions within 0.03 mm. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
