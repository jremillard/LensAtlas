# Projection zoom lens, 17 elements, 65.52 to 45.233 mm, f/2.5

- lens: US8976457B2/example-11
- source: US8976457B2
- example: Example 11, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 65.52 to 45.233
- f_number: 2.5
- half_field_deg: 17 to 23.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 65.52 to 45.233 mm at f/2.5, with
a half field of 17 to 23.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d13 | d17 | d19 | d23 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 65.52 | 2.5 | 17 | 35.196 | 0.564 | 102.937 | 2.526 | 0.81 |
| 2 | 54.279 | 2.5 | 20.2 | 84.415 | 0.503 | 50.594 | 5.712 | 0.175 |
| 3 | 45.233 | 2.5 | 23.9 | 129.779 | 1.442 | 2.5 | 7.502 | 0.433 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 192.444 | 13.139 | 1.5168 / 64.20 |  |
| 3 | -23435.669 | 6 | air |  |
| 4 | 164.864 | 8.94 | 1.618 / 63.39 |  |
| 5 | 69.702 | 15.484 | air |  |
| 6 | -857.317 | 7.303 | 1.497 / 81.61 |  |
| 7 | 92.158 | 13.831 | air |  |
| 8 | -144.99 | 6.459 | 1.72916 / 54.67 |  |
| 9 | 142.276 | 24.072 | air |  |
| 10 | 321.398 | 4.622 | 1.6727 / 32.17 |  |
| 11 | 135.287 | 1.969 | air |  |
| 12 | 143.482 | 17.237 | 1.6968 / 55.46 |  |
| 13 | -116.963 | d13 | air |  |
| 14 | -94.796 | 5.363 | 1.51742 / 52.15 |  |
| 15 | 182.488 | 4.592 | air |  |
| 16 | 607.818 | 8.698 | 1.497 / 81.61 |  |
| 17 | -141.441 | d17 | air |  |
| 18 | 177.093 | 13.038 | 1.497 / 81.61 |  |
| 19 | -123.955 | d19 | air |  |
| 20 | -239.74 | 3.185 | 1.497 / 81.61 |  |
| 21 | 81.197 | 1.437 | air |  |
| 22 | 78.796 | 6.19 | 1.8061 / 40.73 |  |
| 23 | 719.626 | d23 | air |  |
| 24 | infinity | 69.418 | air | stop |
| 25 | -59.423 | 2.93 | 1.883 / 40.80 |  |
| 26 | 198.306 | 2.573 | air |  |
| 27 | 353.506 | 8.17 | 1.497 / 81.61 |  |
| 28 | -84.919 | 0.7 | air |  |
| 29 | 184.483 | 12.664 | 1.497 / 81.61 |  |
| 30 | -76.07 | 0.7 | air |  |
| 31 | 215.491 | 3.992 | 1.7433 / 49.22 |  |
| 32 | 78.702 | 2.467 | air |  |
| 33 | 87.258 | 11.072 | 1.497 / 81.61 |  |
| 34 | -262.726 | 0.7 | air |  |
| 35 | 111.127 | 7.11 | 1.497 / 81.61 |  |
| 36 | infinity | 19 | air |  |
| 37 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 5 | air |  |
| 39 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 40 | infinity | d40 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.52 | mm | 0.262 | printed | Table 11 |
| f_2 | focal length | position 2 | 54.279 | mm | 0.217 | printed | Table 11 |
| f_3 | focal length | position 3 | 45.233 | mm | 0.181 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
