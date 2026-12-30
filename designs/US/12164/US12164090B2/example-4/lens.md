# Camera lens, 10 elements, 75.744 mm, f/1.455

- lens: US12164090B2/example-4
- source: US12164090B2
- example: Example 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 75.744
- f_number: 1.455
- half_field_deg: 16.317
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Tamron Co., Ltd. from the patent "Imaging apparatus and moving body". It has 10
elements with spherical surfaces only. The focal length is 75.744 mm at f/1.455, with a half field
of 16.317 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.317 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d11 | focal length |
|---|---|---|---|---|
| 1 | infinity | 2.681 | 16.323 | 75.744 |
| 2 | 2813.666 | 5.24 | 13.764 | not given |
| 3 | 1080.509 | 9.667 | 9.338 | not given |
| 4 | 663.967 | 14.551 | 4.454 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5589 | 8.873 | 1.8042 / 46.5 | element 1 |
| 2 | 785.0877 | 0.215 | air |  |
| 3 | 47.9893 | 4.34 | 1.72916 / 54.67 | element 2 |
| 4 | 83.436 | 6.581 | air |  |
| 5 | -6985.5575 | 1.73 | 1.78472 / 25.72 | element 3 |
| 6 | 39.2274 | 9.61 | air |  |
| 7 | infinity | 2.67 | air | stop |
| 8 | 60.8077 | 4.59 | 1.8042 / 46.5 | element 4 |
| 9 | 997.7238 | d9 | air |  |
| 10 | -1052.0018 | 1.131 | 1.48749 / 70.44 | element 5 |
| 11 | 35.4148 | d11 | air |  |
| 12 | 77.5735 | 5.508 | 1.72916 / 54.67 | element 6 |
| 13 | -79.5596 | 2.447 | air |  |
| 14 | -81.5322 | 1.634 | 1.78472 / 25.72 | element 7 |
| 15 | 40.299 | 13.29 | 1.98001 / 32.71 | element 8 |
| 16 | -36.4388 | 1.63 | 1.57522 / 43.85 | element 9 |
| 17 | -204.3736 | 4.252 | air |  |
| 18 | -44.1137 | 1.233 | 1.85883 / 30 | element 10 |
| 19 | -107.0057 | 19.587 | air |  |
| 20 | infinity | 2.5 | 1.51633 / 64.15 | plate |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.744 | mm | 0.303 | printed | tables 18 to 20 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: rays near the edge of the picture lose part of the light in the real lens. The free radii
  of the table (column h of the patent) do that; without them the rays at the edge spread by half a
  millimeter.
- The table was read by an AI from the text of the patent and traced before it was taken.
