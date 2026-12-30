# Projection zoom lens, 18 elements, 36.7 to 22.47 mm, f/2.48 to 2.1

- lens: US9983392B2/example-1
- source: US9983392B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.7 to 22.47
- f_number: 2.48 to 2.1
- half_field_deg: 18.11 to 28.11
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection zoom lens and image projection
apparatus". It has 18 elements with spherical surfaces only. The focal length is 36.7 to 22.47 mm at
f/2.48 to 2.1, with a half field of 18.11 to 28.11 degrees. The table gives 3 positions.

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
| 1 | 36.7 | 2.48 | 18.11 | 9.8 | 6.97 | 1 | 39.34 | 3.88 | 18.67 |
| 2 | 28.71 | 2.27 | 22.68 | 9.8 | 6.82 | 18.09 | 22.4 | 12.89 | 9.66 |
| 3 | 22.47 | 2.1 | 28.11 | 9.8 | 34.47 | 3.29 | 9.55 | 21.55 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.14 | 11.16 | 1.5168 / 64.20 |  |
| 2 | -43786.25 | 0.2 | air |  |
| 3 | 85.92 | 3.68 | 1.58913 / 61.25 |  |
| 4 | 40.07 | 11.43 | air |  |
| 5 | 260.81 | 2.76 | 1.497 / 81.61 |  |
| 6 | 42.43 | 14.67 | air |  |
| 7 | -49.22 | 2.46 | 1.69895 / 30.05 |  |
| 8 | 282.87 | d8 | air |  |
| 9 | -89.98 | 4.83 | 1.8061 / 40.73 |  |
| 10 | -46.89 | d10 | air |  |
| 11 | -50.49 | 2.39 | 1.56732 / 42.84 |  |
| 12 | 464.22 | 2.01 | air |  |
| 13 | 842.62 | 6.02 | 1.72916 / 54.67 |  |
| 14 | -63.02 | d14 | air |  |
| 15 | 66.56 | 5.02 | 1.7725 / 49.62 |  |
| 16 | 771.19 | d16 | air |  |
| 17 | 145.3 | 2.3 | 1.48749 / 70.44 |  |
| 18 | 42.14 | 6.35 | air |  |
| 19 | -50.67 | 2.15 | 1.51742 / 52.15 |  |
| 20 | 90.24 | 6.7 | air |  |
| 21 | 96.56 | 4.15 | 1.80809 / 22.76 |  |
| 22 | -198.04 | 2.02 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 779.38 | 7.64 | 1.437 / 95.10 |  |
| 25 | -31 | 2.46 | air |  |
| 26 | -28.23 | 1.89 | 1.8061 / 33.27 |  |
| 27 | -70.29 | 1 | air |  |
| 28 | 75.76 | 7.15 | 1.497 / 81.61 |  |
| 29 | -58.54 | 16.67 | air |  |
| 30 | 119.5 | 4.78 | 1.55032 / 75.50 |  |
| 31 | -75.87 | 4.82 | air |  |
| 32 | -55.53 | 1.8 | 1.8061 / 40.73 |  |
| 33 | 41.84 | 4.27 | air |  |
| 34 | 52.38 | 8.89 | 1.437 / 95.10 |  |
| 35 | -50.69 | d35 | air |  |
| 36 | 61.46 | 4.66 | 1.6968 / 55.46 |  |
| 37 | infinity | 19 | air |  |
| 38 | infinity | 25 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 3 | air |  |
| 40 | infinity | 1.1 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.7 | mm | 0.184 | printed | Table 1 |
| f_2 | focal length | position 2 | 28.71 | mm | 0.144 | printed | Table 1 |
| f_3 | focal length | position 3 | 22.47 | mm | 0.112 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints lengths and refractive indices with two decimals only. The Abbe numbers name the
  glasses, so the five-digit indices of these glasses are used here, as in other patents of the same
  maker (1.52 / 64.20 is 1.51680, 1.50 / 81.61 is 1.49700 and so on). With them the focal lengths
  come within 0.4 % of the printed ones; with the rounded indices they are 1 to 3 % off. The rest
  comes from the rounded lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
