# Projection zoom lens, 19 elements, 36.59 to 48.442 mm, f/2.416 to 2.5

- lens: US11181722B2/example-2
- source: US11181722B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.59 to 48.442
- f_number: 2.416 to 2.5
- half_field_deg: 31.589 to 24.914
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 19 elements with spherical surfaces only. The focal length is 36.59 to 48.442 mm at f/2.416
to 2.5, with a half field of 31.589 to 24.914 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d14 | d19 | d26 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.59 | 2.416 | 31.589 | 14.517 | 61.614 | 2.936 | 32.803 | 5.008 |
| 2 | 42.093 | 2.452 | 28.126 | 20.259 | 46.499 | 12.309 | 18.157 | 19.654 |
| 3 | 48.442 | 2.5 | 24.914 | 20.983 | 35.705 | 22.378 | 3.296 | 34.515 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.367 | 8.665 | 1.70154 / 41.15 |  |
| 2 | 101.385 | 14.589 | air |  |
| 3 | 151.571 | 18.579 | 1.6727 / 32.17 |  |
| 4 | 924.12 | 7.661 | air |  |
| 5 | 144.735 | 7.17 | 1.67003 / 47.23 |  |
| 6 | 69.659 | 22.17 | air |  |
| 7 | -2746.197 | 5.891 | 1.7552 / 27.53 |  |
| 8 | 71.785 | 26.757 | air |  |
| 9 | 94.325 | 18.392 | 1.5168 / 64.20 |  |
| 10 | -123.924 | 0.2 | air |  |
| 11 | infinity | 3.92 | 1.497 / 81.61 |  |
| 12 | 85.754 | d12 | air |  |
| 13 | -209.728 | 4.549 | 1.497 / 81.61 |  |
| 14 | 176.257 | d14 | air |  |
| 15 | infinity | 5.345 | air |  |
| 16 | 601.081 | 8.186 | 1.58913 / 61.25 |  |
| 17 | -122.181 | 0.2 | air |  |
| 18 | 88.794 | 5.921 | 1.7859 / 43.93 |  |
| 19 | 388.048 | d19 | air |  |
| 20 | -4292.03 | 2.529 | 1.437 / 95.10 |  |
| 21 | 71.947 | 9.016 | air |  |
| 22 | -102.798 | 2.932 | 1.437 / 95.10 |  |
| 23 | 102.798 | 31.475 | air |  |
| 24 | 152.905 | 7.623 | 1.58144 / 40.89 |  |
| 25 | -199.306 | 12.322 | air |  |
| 26 | infinity | d26 | air | stop |
| 27 | 178.078 | 8.912 | 1.497 / 81.61 |  |
| 28 | -106.988 | 9.648 | air |  |
| 29 | -88.313 | 3.448 | 1.883 / 40.80 |  |
| 30 | 110.346 | 5.983 | air |  |
| 31 | 196.583 | 7.619 | 1.497 / 81.61 |  |
| 32 | -98.441 | 39.669 | air |  |
| 33 | 155.237 | 11.597 | 1.437 / 95.10 |  |
| 34 | -97.877 | 0.203 | air |  |
| 35 | 363.566 | 3.745 | 1.883 / 40.80 |  |
| 36 | 82.441 | 3.768 | air |  |
| 37 | 107.26 | 6.964 | 1.497 / 81.61 |  |
| 38 | infinity | d38 | air |  |
| 39 | 104.818 | 10.313 | 1.497 / 81.61 |  |
| 40 | -436.116 | 22.013 | air |  |
| 41 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 42 | infinity | 5 | air |  |
| 43 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 44 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.59 | mm | 0.146 | printed | Table 2 |
| f_2 | focal length | position 2 | 42.093 | mm | 0.168 | printed | Table 2 |
| f_3 | focal length | position 3 | 48.442 | mm | 0.194 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
