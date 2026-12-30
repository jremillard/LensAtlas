# Projection zoom lens, 18 elements, 59.92 to 36.7 mm, f/2.52 to 2.1

- lens: US9983392B2/example-2
- source: US9983392B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 59.92 to 36.7
- f_number: 2.52 to 2.1
- half_field_deg: 11.32 to 18.11
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection zoom lens and image projection
apparatus". It has 18 elements with spherical surfaces only. The focal length is 59.92 to 36.7 mm at
f/2.52 to 2.1, with a half field of 11.32 to 18.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d14 | d16 | d23 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 59.92 | 2.52 | 11.32 | 12.63 | 7.13 | 1 | 42.48 | 3.2 | 15.87 |
| 2 | 46.88 | 2.3 | 14.36 | 12.63 | 7.13 | 16.79 | 26.69 | 10.32 | 8.76 |
| 3 | 36.7 | 2.1 | 18.11 | 12.63 | 21.89 | 14.96 | 13.78 | 18.07 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.86 | 14.33 | 1.713 / 53.94 |  |
| 2 | 528.23 | 0.22 | air |  |
| 3 | 163.94 | 5.79 | 1.48749 / 70.44 |  |
| 4 | 36.89 | 13.62 | air |  |
| 5 | -510.39 | 2.56 | 1.54072 / 47.20 |  |
| 6 | 103.44 | 7.37 | air |  |
| 7 | -74.62 | 2.51 | 1.64769 / 33.84 |  |
| 8 | 76.74 | d8 | air |  |
| 9 | -82.4 | 4.2 | 1.7433 / 49.22 |  |
| 10 | -47.87 | d10 | air |  |
| 11 | -47.15 | 2.41 | 1.54072 / 47.20 |  |
| 12 | -124.33 | 0.2 | air |  |
| 13 | -637.74 | 4.93 | 1.618 / 63.39 |  |
| 14 | -66.34 | d14 | air |  |
| 15 | 62.02 | 5.53 | 1.618 / 63.39 |  |
| 16 | 37744.75 | d16 | air |  |
| 17 | -160.67 | 1.76 | 1.5168 / 64.20 |  |
| 18 | 61.67 | 5.24 | air |  |
| 19 | -64.18 | 2.29 | 1.5168 / 64.20 |  |
| 20 | 81.83 | 2.14 | air |  |
| 21 | 89.01 | 3.47 | 1.80809 / 22.76 |  |
| 22 | -321.35 | 1.57 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 457.79 | 8.35 | 1.437 / 95.10 |  |
| 25 | -30.74 | 2.25 | air |  |
| 26 | -28.93 | 1.95 | 1.8061 / 33.27 |  |
| 27 | -50.24 | 1 | air |  |
| 28 | 48.49 | 6.89 | 1.497 / 81.61 |  |
| 29 | -127.83 | 14.67 | air |  |
| 30 | 322.35 | 4.34 | 1.437 / 95.10 |  |
| 31 | -58.25 | 4.97 | air |  |
| 32 | -43.03 | 1.69 | 1.60342 / 38.01 |  |
| 33 | 36.66 | 9.5 | air |  |
| 34 | 56.23 | 7.77 | 1.437 / 95.10 |  |
| 35 | -65.81 | d35 | air |  |
| 36 | 69.95 | 4.15 | 1.7433 / 49.22 |  |
| 37 | infinity | 19 | air |  |
| 38 | infinity | 25 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 3 | air |  |
| 40 | infinity | 1.1 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 59.92 | mm | 0.3 | printed | Table 2 |
| f_2 | focal length | position 2 | 46.88 | mm | 0.234 | printed | Table 2 |
| f_3 | focal length | position 3 | 36.7 | mm | 0.184 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints lengths and refractive indices with two decimals only. The Abbe numbers name the
  glasses, so the five-digit indices of these glasses are used here, as in other patents of the same
  maker (1.52 / 64.20 is 1.51680, 1.50 / 81.61 is 1.49700 and so on). With them the focal lengths
  come within 0.4 % of the printed ones; with the rounded indices they are 1 to 3 % off. The rest
  comes from the rounded lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
