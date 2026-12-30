# Projection zoom lens, 17 elements, 57.405 to 42.117 mm, f/2.5

- lens: US8976457B2/example-5
- source: US8976457B2
- example: Example 5, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.405 to 42.117
- f_number: 2.5
- half_field_deg: 19.1 to 25.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.405 to 42.117 mm at f/2.5, with
a half field of 19.1 to 25.4 degrees. The table gives 3 positions.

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
| 1 | 57.405 | 2.5 | 19.1 | 60.674 | 17.684 | 1.795 | 97 | 0.634 |
| 2 | 49.292 | 2.5 | 21.9 | 64.604 | 60.755 | 1.291 | 50.503 | 0.152 |
| 3 | 42.117 | 2.5 | 25.4 | 68.809 | 102.569 | 2.775 | 3 | 0.184 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 176.773 | 9.986 | 1.5168 / 64.20 |  |
| 3 | 1583.005 | 0.5 | air |  |
| 4 | 138.109 | 6.004 | 1.48749 / 70.44 |  |
| 5 | 69.744 | 13.917 | air |  |
| 6 | 351.846 | 5.038 | 1.59282 / 68.63 |  |
| 7 | 81.941 | 15.429 | air |  |
| 8 | -173.448 | 4.441 | 1.59282 / 68.63 |  |
| 9 | 127.593 | d9 | air |  |
| 10 | 947.679 | 6.478 | 1.80518 / 25.46 |  |
| 11 | 129.764 | 2.308 | air |  |
| 12 | 136.031 | 13.342 | 1.70154 / 41.15 |  |
| 13 | -137.987 | 17.95 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -100.796 | 5.752 | 1.7433 / 49.22 |  |
| 16 | 230.727 | 2.91 | air |  |
| 17 | 328.559 | 9.787 | 1.59282 / 68.63 |  |
| 18 | -129.239 | d18 | air |  |
| 19 | 237.513 | 11.233 | 1.48749 / 70.44 |  |
| 20 | -118.837 | d20 | air |  |
| 21 | infinity | 4.198 | air | stop |
| 22 | -282.255 | 3.227 | 1.48749 / 70.44 |  |
| 23 | 88.012 | 16.505 | air |  |
| 24 | 103.72 | 6.816 | 1.883 / 40.80 |  |
| 25 | -515.326 | 58.237 | air |  |
| 26 | -70.784 | 3.794 | 1.883 / 40.80 |  |
| 27 | 143.434 | 10.662 | air |  |
| 28 | 363.661 | 6.817 | 1.43875 / 94.99 |  |
| 29 | -109.954 | 0.7 | air |  |
| 30 | 227.443 | 11.854 | 1.43875 / 94.99 |  |
| 31 | -70.491 | 0.7 | air |  |
| 32 | 228.703 | 3.815 | 1.883 / 40.80 |  |
| 33 | 79.235 | 2.838 | air |  |
| 34 | 88.427 | 9.784 | 1.43875 / 94.99 |  |
| 35 | -358.194 | 0.7 | air |  |
| 36 | 116.858 | 8.772 | 1.497 / 81.61 |  |
| 37 | -278.858 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.405 | mm | 0.23 | printed | Table 5 |
| f_2 | focal length | position 2 | 49.292 | mm | 0.197 | printed | Table 5 |
| f_3 | focal length | position 3 | 42.117 | mm | 0.168 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
