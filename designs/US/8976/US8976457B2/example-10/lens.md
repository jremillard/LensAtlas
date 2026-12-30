# Projection zoom lens, 17 elements, 65.559 to 45.263 mm, f/2.5

- lens: US8976457B2/example-10
- source: US8976457B2
- example: Example 10, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 65.559 to 45.263
- f_number: 2.5
- half_field_deg: 17 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 65.559 to 45.263 mm at f/2.5, with
a half field of 17 to 23.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d17 | d19 | d23 | d40 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 65.559 | 2.5 | 17 | 38.095 | 46.064 | 2.364 | 98.741 | 2 | 0.857 |
| 2 | 54.316 | 2.5 | 20.2 | 40.425 | 95.152 | 0.5 | 49.193 | 1.995 | 0.176 |
| 3 | 45.263 | 2.5 | 23.8 | 43.039 | 137.688 | 2.262 | 2.5 | 1.775 | 0.309 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 176.662 | 12.224 | 1.5168 / 64.20 |  |
| 3 | infinity | 6 | air |  |
| 4 | 164.286 | 8.136 | 1.497 / 81.61 |  |
| 5 | 72.127 | 13.948 | air |  |
| 6 | 810.287 | 4.878 | 1.497 / 81.61 |  |
| 7 | 94.629 | 14.897 | air |  |
| 8 | -136.664 | 6.558 | 1.6968 / 55.46 |  |
| 9 | 136.664 | d9 | air |  |
| 10 | infinity | 7.16 | 1.72342 / 37.99 |  |
| 11 | 147.401 | 2.207 | air |  |
| 12 | 153.026 | 16.721 | 1.6968 / 55.46 |  |
| 13 | -118.984 | d13 | air |  |
| 14 | -90.654 | 4.327 | 1.51742 / 52.15 |  |
| 15 | 209.909 | 2.987 | air |  |
| 16 | 334.317 | 10.252 | 1.497 / 81.61 |  |
| 17 | -130.599 | d17 | air |  |
| 18 | 261.415 | 11.243 | 1.497 / 81.61 |  |
| 19 | -125.491 | d19 | air |  |
| 20 | -202.538 | 3.289 | 1.497 / 81.61 |  |
| 21 | 90.359 | 1.306 | air |  |
| 22 | 85.447 | 6.617 | 1.8061 / 40.73 |  |
| 23 | infinity | d23 | air |  |
| 24 | infinity | 67.718 | air | stop |
| 25 | -63.915 | 4.482 | 1.883 / 40.80 |  |
| 26 | 151.828 | 2.545 | air |  |
| 27 | 227.532 | 10.035 | 1.497 / 81.61 |  |
| 28 | -90.203 | 3.086 | air |  |
| 29 | 166.084 | 12.957 | 1.497 / 81.61 |  |
| 30 | -79.937 | 0.7 | air |  |
| 31 | 269.273 | 4.011 | 1.7433 / 49.22 |  |
| 32 | 75.765 | 2.492 | air |  |
| 33 | 83.768 | 11.174 | 1.497 / 81.61 |  |
| 34 | -293.986 | 0.7 | air |  |
| 35 | 113.625 | 6.982 | 1.497 / 81.61 |  |
| 36 | infinity | 19 | air |  |
| 37 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 5 | air |  |
| 39 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 40 | infinity | d40 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.559 | mm | 0.262 | printed | Table 10 |
| f_2 | focal length | position 2 | 54.316 | mm | 0.217 | printed | Table 10 |
| f_3 | focal length | position 3 | 45.263 | mm | 0.181 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
