# Projection zoom lens, 16 elements, 30.03 to 20.27 mm, f/2.33 to 2.1

- lens: US9983392B2/example-4
- source: US9983392B2
- example: Example 4, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.03 to 20.27
- f_number: 2.33 to 2.1
- half_field_deg: 20.69 to 29.22
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection zoom lens and image projection
apparatus". It has 16 elements with spherical surfaces only. The focal length is 30.03 to 20.27 mm
at f/2.33 to 2.1, with a half field of 20.69 to 29.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 | d19 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.03 | 2.33 | 20.69 | 5.95 | 19.87 | 25.47 | 2.44 | 14.1 |
| 2 | 24.67 | 2.22 | 24.69 | 5.91 | 31.51 | 13.88 | 8.41 | 8.13 |
| 3 | 20.27 | 2.1 | 29.22 | 9.06 | 38.23 | 4 | 15.54 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.48 | 9.58 | 1.5168 / 64.20 |  |
| 2 | -10423.68 | 0.2 | air |  |
| 3 | 64.18 | 2.77 | 1.58913 / 61.25 |  |
| 4 | 31.84 | 9.03 | air |  |
| 5 | 96.55 | 2.14 | 1.7433 / 49.22 |  |
| 6 | 38.29 | 12.24 | air |  |
| 7 | -42.99 | 2.09 | 1.58144 / 40.89 |  |
| 8 | 501.3 | d8 | air |  |
| 9 | -56.82 | 2.8 | 1.80809 / 22.76 |  |
| 10 | 93.06 | 2.89 | air |  |
| 11 | 156.12 | 7.84 | 1.91082 / 35.25 |  |
| 12 | -46.18 | d12 | air |  |
| 13 | 72.04 | 4.07 | 1.7433 / 49.22 |  |
| 14 | -239.38 | d14 | air |  |
| 15 | -110.96 | 1.46 | 1.60311 / 60.69 |  |
| 16 | 34.7 | 2.63 | air |  |
| 17 | 40.53 | 3.03 | 1.80809 / 22.76 |  |
| 18 | 112.5 | 2.96 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 29.18 | 8.55 | 1.497 / 81.61 |  |
| 21 | -49.69 | 4.13 | air |  |
| 22 | -33.52 | 1.5 | 1.65844 / 50.85 |  |
| 23 | 27.82 | 5.91 | air |  |
| 24 | 118.12 | 5.61 | 1.497 / 81.61 |  |
| 25 | -43.24 | 0.2 | air |  |
| 26 | 59.97 | 9.25 | 1.497 / 81.61 |  |
| 27 | -29.1 | 0.35 | air |  |
| 28 | -39.5 | 1.76 | 1.8061 / 33.27 |  |
| 29 | 52.88 | 3.03 | air |  |
| 30 | 77.18 | 6.38 | 1.497 / 81.61 |  |
| 31 | -60.35 | d31 | air |  |
| 32 | 49.91 | 5.75 | 1.618 / 63.39 |  |
| 33 | -285.13 | 17.97 | air |  |
| 34 | infinity | 25 | 1.5168 / 64.20 | plane plate |
| 35 | infinity | 3 | air |  |
| 36 | infinity | 1.1 | 1.48749 / 70.44 | plane plate |
| 37 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.03 | mm | 0.15 | printed | Table 4 |
| f_2 | focal length | position 2 | 24.67 | mm | 0.123 | printed | Table 4 |
| f_3 | focal length | position 3 | 20.27 | mm | 0.101 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints lengths and refractive indices with two decimals only. The Abbe numbers name the
  glasses, so the five-digit indices of these glasses are used here, as in other patents of the same
  maker (1.52 / 64.20 is 1.51680, 1.50 / 81.61 is 1.49700 and so on). With them the focal lengths
  come within 0.4 % of the printed ones; with the rounded indices they are 1 to 3 % off. The rest
  comes from the rounded lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
