# Projection zoom lens, 17 elements, 57.403 to 42.116 mm, f/2.5

- lens: US8976457B2/example-6
- source: US8976457B2
- example: Example 6, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.403 to 42.116
- f_number: 2.5
- half_field_deg: 19.2 to 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.403 to 42.116 mm at f/2.5, with
a half field of 19.2 to 25.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | d20 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 57.403 | 2.5 | 19.2 | 41.328 | 12.722 | 3.699 | 89.688 | 0.831 |
| 2 | 49.292 | 2.5 | 22.2 | 40.999 | 56.138 | 3.613 | 46.688 | 0.446 |
| 3 | 42.116 | 2.5 | 25.5 | 41.091 | 99.519 | 3.828 | 3 | 0.202 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 205.059 | 10.699 | 1.5168 / 64.20 |  |
| 3 | 2013.045 | 2 | air |  |
| 4 | 148.722 | 8.346 | 1.6968 / 55.46 |  |
| 5 | 75.045 | 16.12 | air |  |
| 6 | 3823.361 | 6.868 | 1.59282 / 68.63 |  |
| 7 | 93.14 | 13.882 | air |  |
| 8 | -191.387 | 4.759 | 1.497 / 81.61 |  |
| 9 | 132.857 | d9 | air |  |
| 10 | -464.969 | 6.315 | 1.64769 / 33.84 |  |
| 11 | 146.752 | 2.309 | air |  |
| 12 | 155.089 | 15.471 | 1.7433 / 49.22 |  |
| 13 | -130.597 | 49.054 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -94.956 | 5.215 | 1.57135 / 52.95 |  |
| 16 | 227.221 | d16 | air |  |
| 17 | 632.475 | 7.158 | 1.497 / 81.61 |  |
| 18 | -130.306 | 0.2 | air |  |
| 19 | 202.454 | 9.727 | 1.497 / 81.61 |  |
| 20 | -120.848 | d20 | air |  |
| 21 | infinity | 4.772 | air | stop |
| 22 | -198.426 | 3.29 | 1.497 / 81.61 |  |
| 23 | 83.286 | 3.353 | air |  |
| 24 | 85.864 | 7.037 | 1.8061 / 40.73 |  |
| 25 | -843.974 | 66.625 | air |  |
| 26 | -66.126 | 3.052 | 1.883 / 40.80 |  |
| 27 | 154.436 | 2.918 | air |  |
| 28 | 232.02 | 7.939 | 1.497 / 81.61 |  |
| 29 | -94.546 | 0.702 | air |  |
| 30 | 157.099 | 12.178 | 1.497 / 81.61 |  |
| 31 | -78.971 | 0.7 | air |  |
| 32 | 261.478 | 3.839 | 1.7859 / 43.93 |  |
| 33 | 75.377 | 3.109 | air |  |
| 34 | 86.33 | 10.207 | 1.497 / 81.61 |  |
| 35 | -330.39 | 0.7 | air |  |
| 36 | 123.912 | 7.459 | 1.497 / 81.61 |  |
| 37 | -523.725 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.403 | mm | 0.23 | printed | Table 6 |
| f_2 | focal length | position 2 | 49.292 | mm | 0.197 | printed | Table 6 |
| f_3 | focal length | position 3 | 42.116 | mm | 0.168 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
