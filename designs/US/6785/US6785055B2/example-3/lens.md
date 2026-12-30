# Zoom lens, 14 elements, 26.5 to 30.69 mm, f/2.48 to 2.5

- lens: US6785055B2/example-3
- source: US6785055B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.5 to 30.69
- f_number: 2.48 to 2.5
- half_field_deg: 23.4 to 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 26.5 to 30.69 mm at f/2.48 to 2.5, with a half field of
23.4 to 26.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d18 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.69 | 2.48 | 23.4 | 3 | 3 | 11.5 | 14.6 | 6.4 | 0.574 |
| 2 | 28.552 | 2.49 | 25 | 3.201 | 7.087 | 7.212 | 17.352 | 3.648 | 0.574 |
| 3 | 26.5 | 2.5 | 26.65 | 3.672 | 10.92 | 2.908 | 20.22 | 0.78 | 0.574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.9 | 2.5 | 1.713 / 53.93 | element 1 |
| 2 | 33.336 | 7.7 | air |  |
| 3 | 138.36 | 5.7 | 1.744 / 44.93 | element 2 |
| 4 | -89.42 | 0.2 | air |  |
| 5 | 95.654 | 1.9 | 1.62041 / 60.29 | element 3 |
| 6 | 26.475 | 12.5 | air |  |
| 7 | -26.986 | 1.7 | 1.713 / 53.93 | element 4 |
| 8 | -57.186 | d8 | air |  |
| 9 | -46.699 | 1.8 | 1.71736 / 29.5 | element 5 |
| 10 | 98.548 | 9.5 | 1.7725 / 49.77 | element 6 |
| 11 | -36.381 | d11 | air |  |
| 12 | 51 | 5.2 | 1.805 / 40.97 | element 7 |
| 13 | -560.03 | d13 | air |  |
| 14 | 89.78 | 1.4 | 1.62041 / 60.29 | element 8 |
| 15 | 20.52 | 2.1 | air |  |
| 16 | 24.578 | 2.8 | 1.7552 / 27.53 | element 9 |
| 17 | 39.25 | 6 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 289.436 | 8.2 | 1.4931 / 83.58 | element 10 |
| 20 | -26.602 | 1.2 | air |  |
| 21 | -28.898 | 1.9 | 1.8061 / 33.27 | element 11 |
| 22 | 108.692 | 4.6 | air |  |
| 23 | -387.627 | 7.8 | 1.4931 / 83.58 | element 12 |
| 24 | -39.054 | d24 | air |  |
| 25 | 318.607 | 7.5 | 1.4931 / 83.58 | element 13 |
| 26 | -59.95 | 0.2 | air |  |
| 27 | 67.334 | 7.9 | 1.4931 / 83.58 | element 14 |
| 28 | -153.244 | 25.61 | air |  |
| 29 | infinity | 26 | 1.5168 / 64.2 | filter or cover plate |
| 30 | infinity | 5 | air |  |
| 31 | infinity | 3 | 1.50847 / 61.19 | filter or cover plate |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.69 | mm | 0.123 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.574 | mm | 0.03 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 28.552 | mm | 0.114 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.574 | mm | 0.03 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 26.5 | mm | 0.106 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.574 | mm | 0.03 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected, probably faults of the text and not of the printed page: radius of surface 9:
  -46.699 (the text of the patent has 6.699); radius of surface 13: -560.03 (the text of the patent
  has 560.03); radius of surface 23: -387.627 (the text of the patent has 387.627); radius of
  surface 28: -153.244 (the text of the patent has 153.244); d13 at position 1: 11.5 (the text has
  1.5). Only with these numbers does the lens have the printed powers of its groups (Table 17), the
  printed focal lengths and the printed distance to the image at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
