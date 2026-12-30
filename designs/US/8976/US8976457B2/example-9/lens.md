# Projection zoom lens, 17 elements, 57.411 to 42.121 mm, f/2.5

- lens: US8976457B2/example-9
- source: US8976457B2
- example: Example 9, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.411 to 42.121
- f_number: 2.5
- half_field_deg: 19 to 25.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.411 to 42.121 mm at f/2.5, with
a half field of 19 to 25.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d18 | d20 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 57.411 | 2.5 | 19 | 57.302 | 8.392 | 0.7 | 97 | 0.176 |
| 2 | 49.297 | 2.5 | 22.1 | 54.062 | 57.246 | 2.794 | 49.292 | 0.681 |
| 3 | 42.121 | 2.5 | 25.6 | 51.414 | 108.28 | 0.7 | 3 | 0.869 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 179.657 | 10.673 | 1.5168 / 64.20 |  |
| 3 | 2818.33 | 0.908 | air |  |
| 4 | 163.865 | 8.355 | 1.497 / 81.61 |  |
| 5 | 69.865 | 14.652 | air |  |
| 6 | 554.85 | 4.992 | 1.497 / 81.61 |  |
| 7 | 84.524 | 15.094 | air |  |
| 8 | -163.428 | 4.393 | 1.59282 / 68.63 |  |
| 9 | 120.018 | d9 | air |  |
| 10 | -413.413 | 4.539 | 1.59551 / 39.22 |  |
| 11 | 131.458 | 2.059 | air |  |
| 12 | 139.08 | 14.362 | 1.65159 / 58.55 |  |
| 13 | -116.702 | 34.825 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -147.924 | 5.718 | 1.6727 / 32.17 |  |
| 16 | -257.88 | 16.342 | air |  |
| 17 | 905.764 | 6.592 | 1.43875 / 94.99 |  |
| 18 | -153.416 | d18 | air |  |
| 19 | 271.499 | 3.633 | 1.43875 / 94.99 |  |
| 20 | 106837.607 | d20 | air |  |
| 21 | infinity | 4.416 | air | stop |
| 22 | -250.288 | 3.308 | 1.497 / 81.61 |  |
| 23 | 103.469 | 1.749 | air |  |
| 24 | 97.931 | 5.745 | 1.834 / 37.34 |  |
| 25 | infinity | 72.137 | air |  |
| 26 | -69.042 | 4.073 | 1.883 / 40.80 |  |
| 27 | 194.604 | 4.271 | air |  |
| 28 | 285.343 | 8.319 | 1.497 / 81.61 |  |
| 29 | -90.182 | 0.7 | air |  |
| 30 | 168.747 | 11.374 | 1.497 / 81.61 |  |
| 31 | -91.474 | 0.7 | air |  |
| 32 | 143.773 | 3.946 | 1.8061 / 40.73 |  |
| 33 | 67.759 | 2.924 | air |  |
| 34 | 74.315 | 10.873 | 1.497 / 81.61 |  |
| 35 | -569.009 | 0.7 | air |  |
| 36 | 151.49 | 5.647 | 1.497 / 81.61 |  |
| 37 | -2524.36 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.411 | mm | 0.23 | printed | Table 9 |
| f_2 | focal length | position 2 | 49.297 | mm | 0.197 | printed | Table 9 |
| f_3 | focal length | position 3 | 42.121 | mm | 0.168 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
