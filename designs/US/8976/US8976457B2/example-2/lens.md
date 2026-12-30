# Projection zoom lens, 16 elements, 65.55 to 45.259 mm, f/2.5

- lens: US8976457B2/example-2
- source: US8976457B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 65.55 to 45.259
- f_number: 2.5
- half_field_deg: 17 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 16 elements with spherical surfaces only. The focal length is 65.55 to 45.259 mm at f/2.5, with
a half field of 17 to 24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d12 | d16 | d18 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 65.55 | 2.5 | 17 | 51.318 | 14.167 | 1.89 | 92.317 | 0.758 |
| 2 | 54.311 | 2.5 | 20.2 | 53.698 | 58.157 | 1.344 | 46.493 | 0.237 |
| 3 | 45.259 | 2.5 | 24 | 56.307 | 97.604 | 2.996 | 2.785 | 0.519 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | 149.558 | 14.852 | 1.5168 / 64.20 |  |
| 3 | -2194.282 | 0.5 | air |  |
| 4 | 152.354 | 4.762 | 1.497 / 81.61 |  |
| 5 | 64.218 | 21.999 | air |  |
| 6 | -209.441 | 3.842 | 1.62004 / 36.30 |  |
| 7 | 104.134 | 10.154 | air |  |
| 8 | -419.775 | 3.897 | 1.497 / 81.61 |  |
| 9 | 159.415 | d9 | air |  |
| 10 | -756.258 | 7.22 | 1.713 / 53.94 |  |
| 11 | -129.383 | 52.151 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | -81.909 | 4.579 | 1.54814 / 45.82 |  |
| 14 | 224.956 | 4.771 | air |  |
| 15 | 811.919 | 8.22 | 1.5168 / 64.20 |  |
| 16 | -115.062 | d16 | air |  |
| 17 | 205.757 | 11.616 | 1.497 / 81.61 |  |
| 18 | -112.302 | d18 | air |  |
| 19 | infinity | 3.197 | air | stop |
| 20 | -399.356 | 2.785 | 1.497 / 81.61 |  |
| 21 | 80.789 | 2.154 | air |  |
| 22 | 78.34 | 7.168 | 1.72342 / 37.99 |  |
| 23 | 12223.445 | 67.512 | air |  |
| 24 | -58.611 | 3.599 | 1.8061 / 40.73 |  |
| 25 | 145.556 | 3.332 | air |  |
| 26 | 269.41 | 10.615 | 1.497 / 81.61 |  |
| 27 | -87.095 | 0.2 | air |  |
| 28 | 171.007 | 12.423 | 1.497 / 81.61 |  |
| 29 | -72.593 | 0.2 | air |  |
| 30 | 313.576 | 3.86 | 1.8061 / 40.73 |  |
| 31 | 76.778 | 2.881 | air |  |
| 32 | 85.598 | 8.864 | 1.497 / 81.61 |  |
| 33 | -646.546 | 0.2 | air |  |
| 34 | 95.041 | 6.942 | 1.497 / 81.61 |  |
| 35 | 1388.368 | 19.318 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 39 | infinity | d39 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.55 | mm | 0.262 | printed | Table 2 |
| f_2 | focal length | position 2 | 54.311 | mm | 0.217 | printed | Table 2 |
| f_3 | focal length | position 3 | 45.259 | mm | 0.181 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
