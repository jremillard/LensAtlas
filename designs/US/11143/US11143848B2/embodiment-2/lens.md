# Wide-angle lens for full-frame cine cameras, 14 elements, 35 mm, f/1.7

- lens: US11143848B2/embodiment-2
- source: US11143848B2
- example: Embodiment 2, tables 13A and 13B in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 35.01
- f_number: 1.7
- half_field_deg: 31.67
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed focal length lens from a patent of Austrian Capital Management GmbH for film cameras with a
full-frame sensor. The text gives a focal length of about 35 mm and the F-number 1.7. Two or three
spaces change for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 35.01 | 1.7 | 31.67 | infinity | 3.385 | 12.499 | 5.533 |
| 2 | 34.22 | not given | not given | 656.139 | 4.57 | 7.037 | 9.812 |
| 3 | 33.53 | not given | not given | 314.651 | 5.655 | 1.696 | 14.066 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.21 | 5.576 | 1.538 / 74.7 | asphere |
| 2 | 40.916 | 8.303 | air |  |
| 3 | 80.079 | 4 | 1.800 / 44.2 |  |
| 4 | 31.185 | 30.953 | air |  |
| 5 | -41.735 | 3.829 | 1.613 / 44.5 |  |
| 6 | -1251.683 | 0.25 | air |  |
| 7 | 153.175 | 8.211 | 1.816 / 46.6 |  |
| 8 | -681.623 | d8 | air |  |
| 9 | -124.7 | 5.156 | 1.855 / 24.8 |  |
| 10 | 71.548 | 16.67 | 1.883 / 40.8 |  |
| 11 | -71.789 | 0.435 | air |  |
| 12 | infinity | 4.32 | air |  |
| 13 | 72.3 | 8.984 | 1.808 / 22.8 |  |
| 14 | 600.739 | d14 | air |  |
| 15 | 60.041 | 7.438 | 1.497 / 81.6 |  |
| 16 | 149.182 | 0.25 | air |  |
| 17 | 91.93 | 3 | 1.654 / 39.7 |  |
| 18 | 34.107 | 7.997 | 1.497 / 81.6 |  |
| 19 | 61.872 | d19 | air |  |
| 20 | infinity | 6.508 | air | stop |
| 21 | -45.69 | 3 | 1.883 / 40.8 |  |
| 22 | -136.662 | 0.25 | air | asphere |
| 23 | 44.01 | 14.317 | 1.595 / 67.7 |  |
| 24 | -41.911 | 2.31 | air | asphere |
| 25 | -126.648 | 3 | 1.883 / 40.8 |  |
| 26 | 31.472 | 14.825 | 1.497 / 81.6 |  |
| 27 | -40.583 | 4.454 | air |  |
| 28 | infinity | 2.3 | 1.517 / 64.2 | cover glass |
| 29 | infinity | 47.594 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -16.6834 | 5.545102E-06 | -4.037194E-09 | 3.519854E-12 | -1.754861E-15 | 4.04043E-19 |
| 22 | 0 | 3.32845E-06 | 1.050201E-09 | -1.814281E-13 | -3.249855E-15 | 0 |
| 24 | 0 | 4.521731E-06 | -7.444028E-10 | 4.04692E-12 | -2.22799E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.594 | mm | 0.1 | printed | table 13A in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.594 | mm | 0.1 | printed | table 13A in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.594 | mm | 0.1 | printed | table 13A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are calculated; the text says "about 35 mm".
- The half field is calculated from the largest image height of 21.6 mm in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
