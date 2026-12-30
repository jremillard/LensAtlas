# Zoom lens, 12 elements, 32.5 to 43.976 mm, f/3 to 2.89

- lens: US6785055B2/example-1
- source: US6785055B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 43.976
- f_number: 3 to 2.89
- half_field_deg: 16.8 to 22.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 32.5 to 43.976 mm at f/3 to 2.89, with a half field of
16.8 to 22.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d14 | d19 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 43.976 | 3 | 16.8 | 3.99 | 0.7 | 11.3 | 5.5 | 9.2 | 0.52 |
| 2 | 38.25 | 2.95 | 19.15 | 6.053 | 2.747 | 7.19 | 9.61 | 5.09 | 0.52 |
| 3 | 32.5 | 2.89 | 22.3 | 9.148 | 4.128 | 2.714 | 14.086 | 0.614 | 0.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.44 | 4.7 | 1.62041 / 60.34 | element 1 |
| 2 | -157.44 | 0.2 | air |  |
| 3 | 98.548 | 2 | 1.62041 / 60.34 | element 2 |
| 4 | 27.738 | 15.3 | air |  |
| 5 | -27.075 | 1.6 | 1.5168 / 64.2 | element 3 |
| 6 | 132.895 | d6 | air |  |
| 7 | infinity | 6 | 1.7725 / 49.77 | element 4 |
| 8 | -25.51 | 1.6 | 1.7552 / 27.53 | element 5 |
| 9 | -45.607 | d9 | air |  |
| 10 | 44.493 | 4.6 | 1.7725 / 49.77 | element 6 |
| 11 | -161.152 | d11 | air |  |
| 12 | infinity | 9.2 | air | stop |
| 13 | -40.663 | 1.5 | 1.48749 / 70.44 | element 7 |
| 14 | 40.663 | d14 | air |  |
| 15 | 323.724 | 4.5 | 1.618 / 63.39 | element 8 |
| 16 | -52.163 | 1.6 | 1.80518 / 25.46 | element 9 |
| 17 | 96.651 | 3 | air |  |
| 18 | infinity | 7 | 1.4931 / 83.58 | element 10 |
| 19 | -34.312 | d19 | air |  |
| 20 | 103.351 | 5.3 | 1.5168 / 64.2 | element 11 |
| 21 | -103.351 | 0.3 | air |  |
| 22 | 46.574 | 4.5 | 1.58913 / 61.25 | element 12 |
| 23 | 206.718 | 11.16 | air |  |
| 24 | infinity | 25 | 1.5168 / 64.2 | filter or cover plate |
| 25 | infinity | 5 | air |  |
| 26 | infinity | 3 | 1.50847 / 61.19 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43.976 | mm | 0.176 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.52 | mm | 0.03 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 38.25 | mm | 0.153 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.52 | mm | 0.03 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.52 | mm | 0.03 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected, probably faults of the text and not of the printed page: radius of surface 9:
  -45.607 (the text of the patent has 5.607); radius of surface 11: -161.152 (the text of the patent
  has 161.152); radius of surface 13: -40.663 (the text of the patent has 0.663); radius of surface
  21: -103.351 (the text of the patent has 103.351). Only with these numbers does the lens have the
  printed powers of its groups (Table 17), the printed focal lengths and the printed distance to the
  image at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
