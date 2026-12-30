# Projection zoom lens, 18 elements, 65.548 to 43.698 mm, f/2.5

- lens: US8976457B2/example-3
- source: US8976457B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 65.548 to 43.698
- f_number: 2.5
- half_field_deg: 16.9 to 24.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 18 elements with spherical surfaces only. The focal length is 65.548 to 43.698 mm at f/2.5, with
a half field of 16.9 to 24.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d18 | d22 | d43 |
|---|---|---|---|---|---|---|---|---|
| 1 | 65.548 | 2.5 | 16.9 | 39.061 | 16.548 | 1.021 | 98 | 0.417 |
| 2 | 53.374 | 2.5 | 20.5 | 43.292 | 61.238 | 0.5 | 49.601 | 0.179 |
| 3 | 43.698 | 2.5 | 24.8 | 48.376 | 100.913 | 2.341 | 3 | 0.676 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 191.318 | 10.528 | 1.5168 / 64.20 |  |
| 3 | 126262.626 | 0.3 | air |  |
| 4 | 154.634 | 6.12 | 1.497 / 81.61 |  |
| 5 | 74.219 | 14.025 | air |  |
| 6 | 468.579 | 5.157 | 1.497 / 81.61 |  |
| 7 | 87.554 | 16.518 | air |  |
| 8 | -138.962 | 6.306 | 1.59282 / 68.63 |  |
| 9 | 155.794 | d9 | air |  |
| 10 | -1131.9 | 6.383 | 1.84666 / 23.78 |  |
| 11 | 131.853 | 2.066 | air |  |
| 12 | 139.717 | 15.827 | 1.80099 / 34.97 |  |
| 13 | -135.764 | 34.31 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -84.368 | 5.425 | 1.53995 / 59.46 |  |
| 16 | 184.221 | 3.405 | air |  |
| 17 | 330.886 | 9.46 | 1.43875 / 94.99 |  |
| 18 | -121.91 | d18 | air |  |
| 19 | 207.762 | 8.103 | 1.43875 / 94.99 |  |
| 20 | -220.211 | 0.2 | air |  |
| 21 | -779.733 | 6.856 | 1.43875 / 94.99 |  |
| 22 | -114.424 | d22 | air |  |
| 23 | infinity | 4.867 | air | stop |
| 24 | -180.606 | 3.212 | 1.497 / 81.61 |  |
| 25 | 92.182 | 18.438 | air |  |
| 26 | 114.364 | 7.267 | 1.883 / 40.80 |  |
| 27 | -328.344 | 51.752 | air |  |
| 28 | -75.101 | 4.127 | 1.883 / 40.80 |  |
| 29 | 119.63 | 3.255 | air |  |
| 30 | 207.873 | 8.706 | 1.43875 / 94.99 |  |
| 31 | -89.615 | 6.69 | air |  |
| 32 | 159.717 | 13.247 | 1.497 / 81.61 |  |
| 33 | -73.589 | 0.7 | air |  |
| 34 | 432.852 | 3.903 | 1.744 / 44.90 |  |
| 35 | 70.472 | 2.581 | air |  |
| 36 | 76.59 | 10.26 | 1.497 / 81.61 |  |
| 37 | -559.688 | 0.7 | air |  |
| 38 | 119.198 | 6.208 | 1.497 / 81.61 |  |
| 39 | 13206.55 | 19 | air |  |
| 40 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 5 | air |  |
| 42 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 43 | infinity | d43 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.548 | mm | 0.262 | printed | Table 3 |
| f_2 | focal length | position 2 | 53.374 | mm | 0.213 | printed | Table 3 |
| f_3 | focal length | position 3 | 43.698 | mm | 0.175 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
