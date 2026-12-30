# Projection zoom lens, 20 elements, 22.93 to 15.29 mm, f/2.34 to 2.1

- lens: US9983392B2/example-3
- source: US9983392B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.93 to 15.29
- f_number: 2.34 to 2.1
- half_field_deg: 27.63 to 38.13
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection zoom lens and image projection
apparatus". It has 20 elements with spherical surfaces only. The focal length is 22.93 to 15.29 mm
at f/2.34 to 2.1, with a half field of 27.63 to 38.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 | d27 | d39 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.93 | 2.34 | 27.63 | 2.03 | 14.72 | 8.62 | 19.99 | 19.75 | 13.37 |
| 2 | 18.73 | 2.22 | 32.65 | 2.03 | 17.42 | 13.64 | 12.28 | 25.37 | 7.74 |
| 3 | 15.29 | 2.1 | 38.13 | 2.03 | 15.43 | 22.66 | 5.27 | 30.88 | 2.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.63 | 5.4 | 1.834 / 37.34 |  |
| 2 | 54.86 | 15.67 | air |  |
| 3 | 98.8 | 4.4 | 1.834 / 37.34 |  |
| 4 | 54.97 | 8.88 | air |  |
| 5 | 60.59 | 19.08 | 1.91082 / 35.25 |  |
| 6 | -4132.63 | d6 | air |  |
| 7 | 90.2 | 3.37 | 1.80518 / 25.46 |  |
| 8 | 31.44 | 14.13 | air |  |
| 9 | 219.36 | 3.52 | 1.80809 / 22.76 |  |
| 10 | 43.85 | 14.75 | air |  |
| 11 | 75.34 | 14.59 | 1.48749 / 70.44 |  |
| 12 | -42.61 | 0.2 | air |  |
| 13 | -135.24 | 2.24 | 1.497 / 81.61 |  |
| 14 | 65.22 | d14 | air |  |
| 15 | -86.84 | 2.89 | 1.497 / 81.61 |  |
| 16 | 1395.99 | d16 | air |  |
| 17 | 182.91 | 5.11 | 1.72916 / 54.67 |  |
| 18 | -79.88 | 0.2 | air |  |
| 19 | 54.34 | 3.12 | 1.7859 / 43.93 |  |
| 20 | 129.78 | d20 | air |  |
| 21 | -70.95 | 1.42 | 1.497 / 81.61 |  |
| 22 | 34.51 | 7.27 | air |  |
| 23 | -53.62 | 1.99 | 1.48749 / 70.44 |  |
| 24 | 111.88 | 1.49 | air |  |
| 25 | 74.44 | 4.18 | 1.80809 / 22.76 |  |
| 26 | -131.65 | 1.11 | air |  |
| 27 | infinity | d27 | air | stop |
| 28 | 160.79 | 8.36 | 1.437 / 95.10 |  |
| 29 | -32.16 | 2.56 | air |  |
| 30 | -28.86 | 1.91 | 1.7859 / 43.93 |  |
| 31 | -74.84 | 1 | air |  |
| 32 | 228.12 | 6.52 | 1.497 / 81.61 |  |
| 33 | -45.11 | 3.32 | air |  |
| 34 | 71.49 | 7.34 | 1.437 / 95.10 |  |
| 35 | -63.83 | 3.89 | air |  |
| 36 | -66.19 | 1.95 | 1.76182 / 26.61 |  |
| 37 | 38.78 | 2.46 | air |  |
| 38 | 44.44 | 7.4 | 1.437 / 95.10 |  |
| 39 | -109.62 | d39 | air |  |
| 40 | 50.27 | 5.9 | 1.618 / 63.39 |  |
| 41 | infinity | 19 | air |  |
| 42 | infinity | 25 | 1.5168 / 64.20 | plane plate |
| 43 | infinity | 3 | air |  |
| 44 | infinity | 1.1 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.93 | mm | 0.459 | printed | Table 3 |
| f_2 | focal length | position 2 | 18.73 | mm | 0.375 | printed | Table 3 |
| f_3 | focal length | position 3 | 15.29 | mm | 0.306 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints lengths and refractive indices with two decimals only. The Abbe numbers name the
  glasses, so the five-digit indices of these glasses are used here, as in other patents of the same
  maker (1.52 / 64.20 is 1.51680, 1.50 / 81.61 is 1.49700 and so on). With them the focal lengths
  come within 1.5 % of the printed ones; with the rounded indices they are 1 to 3 % off. The rest
  comes from the rounded lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
