# Projection zoom lens, 17 elements, 57.389 to 42.104 mm, f/2.5

- lens: US8976457B2/example-8
- source: US8976457B2
- example: Example 8, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.389 to 42.104
- f_number: 2.5
- half_field_deg: 19.1 to 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.389 to 42.104 mm at f/2.5, with
a half field of 19.1 to 25.5 degrees. The table gives 3 positions.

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
| 1 | 57.389 | 2.5 | 19.1 | 44.785 | 1.006 | 12.066 | 84.787 | 0.86 |
| 2 | 49.278 | 2.5 | 22.1 | 44.671 | 44.725 | 9.176 | 44.072 | 0.451 |
| 3 | 42.104 | 2.5 | 25.5 | 45.996 | 84.59 | 9.058 | 3 | 0.197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 236.172 | 7.626 | 1.58913 / 61.25 |  |
| 3 | 2480.774 | 2 | air |  |
| 4 | 163.614 | 8.265 | 1.58913 / 61.25 |  |
| 5 | 74.062 | 15.406 | air |  |
| 6 | 3431.827 | 4.845 | 1.497 / 81.61 |  |
| 7 | 84.443 | 15.148 | air |  |
| 8 | -162.506 | 4.31 | 1.497 / 81.61 |  |
| 9 | 128.46 | d9 | air |  |
| 10 | -284.938 | 6.238 | 1.64769 / 33.84 |  |
| 11 | 150.288 | 2.443 | air |  |
| 12 | 163.275 | 15.731 | 1.7433 / 49.22 |  |
| 13 | -120.982 | 62.049 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 296.527 | 10.137 | 1.497 / 81.61 |  |
| 16 | -92.719 | 2.308 | air |  |
| 17 | -88.995 | 4.197 | 1.72916 / 54.67 |  |
| 18 | -5424.759 | d18 | air |  |
| 19 | 868.402 | 7.533 | 1.497 / 81.61 |  |
| 20 | -118.132 | d20 | air |  |
| 21 | infinity | 4.786 | air | stop |
| 22 | -183.451 | 3.172 | 1.497 / 81.61 |  |
| 23 | 79.233 | 1.841 | air |  |
| 24 | 77.069 | 6.678 | 1.8061 / 40.73 |  |
| 25 | -45310.376 | 64.697 | air |  |
| 26 | -57.515 | 2.828 | 1.883 / 40.80 |  |
| 27 | 187.627 | 3.074 | air |  |
| 28 | 367.909 | 7.816 | 1.497 / 81.61 |  |
| 29 | -83.115 | 0.7 | air |  |
| 30 | 192.511 | 12.312 | 1.497 / 81.61 |  |
| 31 | -72.475 | 0.7 | air |  |
| 32 | 160.949 | 3.896 | 1.883 / 40.80 |  |
| 33 | 83.474 | 3.484 | air |  |
| 34 | 103.483 | 8.86 | 1.497 / 81.61 |  |
| 35 | -363.955 | 0.7 | air |  |
| 36 | 136.216 | 7.016 | 1.497 / 81.61 |  |
| 37 | -519.656 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.389 | mm | 0.23 | printed | Table 8 |
| f_2 | focal length | position 2 | 49.278 | mm | 0.197 | printed | Table 8 |
| f_3 | focal length | position 3 | 42.104 | mm | 0.168 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
