# Projection zoom lens, 17 elements, 57.394 to 42.111 mm, f/2.5

- lens: US8976457B2/example-7
- source: US8976457B2
- example: Example 7, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.394 to 42.111
- f_number: 2.5
- half_field_deg: 19.1 to 25.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection lens system and projector". It
has 17 elements with spherical surfaces only. The focal length is 57.394 to 42.111 mm at f/2.5, with
a half field of 19.1 to 25.6 degrees. The table gives 3 positions.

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
| 1 | 57.394 | 2.5 | 19.1 | 52.067 | 5.798 | 2.182 | 80.288 | 0.516 |
| 2 | 49.285 | 2.5 | 22 | 51.799 | 43.595 | 2.274 | 42.667 | 0.244 |
| 3 | 42.111 | 2.5 | 25.6 | 51.52 | 82.674 | 3.14 | 3 | 0.558 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | air |  |
| 2 | 276.445 | 7.583 | 1.5168 / 64.20 |  |
| 3 | -6845.564 | 0.53 | air |  |
| 4 | 155.052 | 7.628 | 1.58913 / 61.25 |  |
| 5 | 74.688 | 14.491 | air |  |
| 6 | 518.575 | 5.073 | 1.497 / 81.61 |  |
| 7 | 80.036 | 16.586 | air |  |
| 8 | -164.081 | 4.542 | 1.497 / 81.61 |  |
| 9 | 149.331 | d9 | air |  |
| 10 | -253.939 | 4.564 | 1.6727 / 32.17 |  |
| 11 | 157.278 | 2.591 | air |  |
| 12 | 176.848 | 12.268 | 1.7859 / 43.93 |  |
| 13 | -130.213 | 67.889 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 202.486 | 11.031 | 1.497 / 81.61 |  |
| 16 | -101.142 | d16 | air |  |
| 17 | -99.041 | 4.08 | 1.63854 / 55.45 |  |
| 18 | 308.308 | 1.775 | air |  |
| 19 | 277.401 | 8.072 | 1.497 / 81.61 |  |
| 20 | -143.839 | d20 | air |  |
| 21 | infinity | 4.722 | air | stop |
| 22 | -182.801 | 3.107 | 1.497 / 81.61 |  |
| 23 | 77.18 | 1.825 | air |  |
| 24 | 74.827 | 6.311 | 1.8061 / 40.73 |  |
| 25 | 1295.891 | 66.233 | air |  |
| 26 | -57.116 | 3.744 | 1.883 / 40.80 |  |
| 27 | 189.184 | 2.677 | air |  |
| 28 | 277.101 | 9.229 | 1.497 / 81.61 |  |
| 29 | -82.327 | 0.7 | air |  |
| 30 | 217.203 | 11.569 | 1.497 / 81.61 |  |
| 31 | -75.5 | 0.7 | air |  |
| 32 | 157.079 | 3.898 | 1.7859 / 43.93 |  |
| 33 | 79.86 | 3.17 | air |  |
| 34 | 93.116 | 10.443 | 1.497 / 81.61 |  |
| 35 | -237.551 | 0.7 | air |  |
| 36 | 122.687 | 5.586 | 1.497 / 81.61 |  |
| 37 | 771.052 | 19 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.394 | mm | 0.23 | printed | Table 7 |
| f_2 | focal length | position 2 | 49.285 | mm | 0.197 | printed | Table 7 |
| f_3 | focal length | position 3 | 42.111 | mm | 0.168 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table of the patent each thickness and each glass stand one line too low, in the line of
  the surface behind them. The names of the variable spaces (d9 is the space behind surface 9 and is
  printed in line 10) prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
