# Projection zoom lens, 17 elements, 49.91 to 37.433 mm, f/2.5

- lens: US8976457B2/example-4
- source: US8976457B2
- example: Example 4, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 49.91 to 37.433
- f_number: 2.5
- half_field_deg: 21.7 to 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 49.91 to 37.433 mm at f/2.5, with
a half field of 21.7 to 28.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d18 | d20 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 49.91 | 2.5 | 21.7 | 73.201 | 8.778 | 1.774 | 95.165 | 0.458 |
| 2 | 43.36 | 2.5 | 24.6 | 76.67 | 51.988 | 0.7 | 49.56 | 0.171 |
| 3 | 37.433 | 2.5 | 28.3 | 79.716 | 96.263 | 0.939 | 2 | 0.364 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 186.74 | 9.584 | 1.5168 / 64.20 |  |
| 3 | 926.947 | 1.027 | air |  |
| 4 | 144.8 | 6.331 | 1.72916 / 54.67 |  |
| 5 | 68.908 | 16.304 | air |  |
| 6 | 475.595 | 5.279 | 1.497 / 81.61 |  |
| 7 | 80.715 | 13.958 | air |  |
| 8 | -491.983 | 6.595 | 1.497 / 81.61 |  |
| 9 | 118.972 | d9 | air |  |
| 10 | -307.05 | 4.552 | 1.7495 / 35.04 |  |
| 11 | 154.496 | 2.063 | air |  |
| 12 | 162.293 | 13.088 | 1.7725 / 49.62 |  |
| 13 | -123.074 | 8.506 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -130.304 | 4.473 | 1.51742 / 52.15 |  |
| 16 | 170.265 | 8.036 | air |  |
| 17 | 697.642 | 6.451 | 1.497 / 81.61 |  |
| 18 | -237.197 | d18 | air |  |
| 19 | 185.561 | 11.818 | 1.497 / 81.61 |  |
| 20 | -135.635 | d20 | air |  |
| 21 | -182.455 | 3.132 | 1.43875 / 94.99 |  |
| 22 | 87.554 | 2.033 | air |  |
| 23 | 88.095 | 5.152 | 1.834 / 37.34 |  |
| 24 | 594.283 | 11.627 | air |  |
| 25 | infinity | 77.292 | air | stop |
| 26 | -71.456 | 3.962 | 1.883 / 40.80 |  |
| 27 | 160.745 | 2.231 | air |  |
| 28 | 176.802 | 9.72 | 1.43875 / 94.99 |  |
| 29 | -81.398 | 0.889 | air |  |
| 30 | 122.868 | 10.184 | 1.497 / 81.61 |  |
| 31 | -126.617 | 0.7 | air |  |
| 32 | 126.09 | 3.903 | 1.883 / 40.80 |  |
| 33 | 74.016 | 4.239 | air |  |
| 34 | 98.949 | 10.067 | 1.497 / 81.61 |  |
| 35 | -212.746 | 0.7 | air |  |
| 36 | 162.467 | 5.95 | 1.497 / 81.61 |  |
| 37 | -554.06 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.91 | mm | 0.2 | printed | Table 4 |
| f_2 | focal length | position 2 | 43.36 | mm | 0.173 | printed | Table 4 |
| f_3 | focal length | position 3 | 37.433 | mm | 0.15 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
