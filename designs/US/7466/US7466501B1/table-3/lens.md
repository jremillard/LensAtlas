# Projection lens, 15 elements, 6.02 mm

- lens: US7466501B1/table-3
- source: US7466501B1
- example: second embodiment, tables 3 and 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very large field of view by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 15 elements. Light is traced from the
screen to the light valve. The focal length is 6.02 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.2618 | 5 | 1.49 / 57.4 | element 1, asphere |
| 2 | 29.6574 | 8.7904 | air | asphere |
| 3 | 745.4079 | 5 | 1.49 / 57.4 | element 2, asphere |
| 4 | -229.5254 | 8.2048 | air | asphere |
| 5 | 160.6157 | 3 | 1.83 / 37.2 | element 3 |
| 6 | 24.7209 | 15.3739 | air |  |
| 7 | -36.9598 | 3 | 1.62 / 60.3 | element 4 |
| 8 | 277.5249 | 3.9725 | air |  |
| 9 | 133.101 | 8.6584 | 1.74 / 49.4 | element 5 |
| 10 | -62.9038 | 80.9756 | air |  |
| 11 | 28.9689 | 4 | 1.73 / 28.5 | element 6 |
| 12 | 101.8383 | 1.0015 | air |  |
| 13 | infinity | 10.5 | air | stop |
| 14 | 89.505 | 3.1 | 1.53 / 56 | element 7, asphere |
| 15 | 48.8754 | 3.3155 | air | asphere |
| 16 | 37.859 | 2.4019 | 1.83 / 42.7 | element 8 |
| 17 | 17.881813 | 7.9966 | 1.5 / 81.6 | element 9 |
| 18 | -16.520084 | 1.6 | 1.83 / 42.7 | element 10 |
| 19 | 49.692488 | 0.2 | air |  |
| 20 | 29.479303 | 9.2186 | 1.5 / 81.6 | element 11 |
| 21 | -15.596432 | 1.6 | 1.83 / 42.7 | element 12 |
| 22 | -26.136182 | 0.9927 | air |  |
| 23 | 77.272679 | 1.6 | 1.83 / 42.7 | element 13 |
| 24 | 22.175587 | 8.981 | 1.5 / 81.6 | element 14 |
| 25 | -65.383445 | 0.2 | air |  |
| 26 | 39.636394 | 7.7323 | 1.49 / 70.2 | element 15 |
| 27 | -51.19072 | 26.3842 | air |  |
| 28 | infinity | 1.05 | 1.51 / 63.1 | cover glass |
| 29 | infinity | 1.1 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.49873E-05 | 1.73214E-05 | -1.04562E-07 | -3.67467E-08 | 2.40061E-09 | -8.19501E-11 | 1.6803E-12 | -2.02676E-14 | 1.27796E-16 | -2.91224E-19 |
| 2 | -1.77066 | 1.64543E-04 | -3.0256E-05 | 1.44744E-07 | 3.58884E-08 | 1.43962E-09 | -1.35644E-10 | 3.50751E-12 | -6.99267E-14 | 1.41782E-15 | -1.34186E-17 |
| 3 | 68.0308 | 7.11054E-05 | -3.61223E-06 | -5.41818E-08 | 1.51511E-08 | 6.54628E-12 | -1.02029E-11 | 1.10537E-14 | 1.83718E-15 | -9.31306E-19 | 1.39157E-19 |
| 4 | -1 | -1.46529E-04 | 5.13432E-05 | -3.83077E-07 | -1.53647E-07 | 1.328E-08 | -6.4765E-10 | 1.90096E-11 | -2.30905E-13 | 0 | 0 |
| 14 | 0 | 0 | -2.73033E-05 | 0 | 6.00516E-08 | 0 | -1.9781E-10 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | -2.99199E-05 | 0 | 6.97797E-08 | 0 | -3.94212E-10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.1 | mm | 0.4 | printed | lens table of second embodiment, tables 3 and 4 in text.md; the wide tolerance is for the rounded indices |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 5.843 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 6.017 mm and the light is sharp 1.13 mm
  behind the cover glass, where the patent has 1.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
