# Projection zoom lens, 21 elements, 8.13 to 8.17 mm, f/1.92

- lens: US10473902B2/example-5
- source: US10473902B2
- example: Example 5, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.13 to 8.17
- f_number: 1.92
- half_field_deg: 68.44 to 68.66
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 21 elements with 4 aspheric surfaces. The focal length is 8.13 to 8.17 mm
at f/1.92, with a half field of 68.44 to 68.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d12 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 8.13 | 1.92 | 68.44 | 10.007 | 1.555 | 70.608 | 1050 |
| 2 | 8.11 | 1.92 | 68.3 | 10.322 | 1.697 | 70.151 | 730 |
| 3 | 8.17 | 1.92 | 68.66 | 9.53 | 1.367 | 71.272 | 2500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.215 | 6 | 1.5094 / 56.6 | asphere |
| 2 | 120.775 | d2 | air | asphere |
| 3 | 66.35 | 3.4 | 1.8515 / 40.78 |  |
| 4 | 34.2 | 18.574 | air |  |
| 5 | 223.6 | 2.4 | 1.8515 / 40.78 |  |
| 6 | 32.2 | 15.932 | air |  |
| 7 | -62.5 | 2.2 | 1.497 / 81.54 |  |
| 8 | 82.25 | 34.516 | air |  |
| 9 | 617 | 6.9 | 1.85478 / 24.8 |  |
| 10 | -149.8 | d10 | air |  |
| 11 | 582 | 6.62 | 1.8515 / 40.78 |  |
| 12 | -128.15 | d12 | air |  |
| 13 | 76.35 | 8.9 | 1.6968 / 55.53 |  |
| 14 | -107 | 1.754 | air |  |
| 15 | -148.15 | 1.8 | 1.80518 / 25.46 |  |
| 16 | 54.3 | 1.321 | air |  |
| 17 | 71.3 | 13.3 | 1.437 / 95.1 |  |
| 18 | -44.7 | 1.39 | air |  |
| 19 | -38.45 | 1.9 | 1.80518 / 25.46 |  |
| 20 | -107.9 | 0.3 | air |  |
| 21 | infinity | 10.29 | 1.48749 / 70.23 |  |
| 22 | -52.4 | 46.211 | air |  |
| 23 | 73.28 | 9 | 1.693 / 53.18 | asphere |
| 24 | 1482 | 69.527 | air | asphere |
| 25 | 144 | 7.28 | 1.90366 / 31.32 |  |
| 26 | -1152 | 70.507 | air |  |
| 27 | 210.8 | 2.6 | 1.8061 / 33.27 |  |
| 28 | 70.05 | 5.613 | air |  |
| 29 | 306 | 8.92 | 1.91082 / 35.25 |  |
| 30 | -90.9 | 36.917 | air |  |
| 31 | -59.85 | 4.97 | 1.497 / 81.54 |  |
| 32 | -46.35 | 55.021 | air |  |
| 33 | 40.7 | 9.04 | 1.437 / 95.1 |  |
| 34 | -56.1 | 2.213 | air |  |
| 35 | -52.85 | 1.6 | 1.78472 / 25.68 |  |
| 36 | 43.45 | 1.363 | air |  |
| 37 | 47.65 | 6.62 | 1.53775 / 74.7 |  |
| 38 | -163.2 | 26.652 | air |  |
| 39 | 2532 | 2.2 | 1.497 / 81.54 |  |
| 40 | 66.55 | 0.88 | air |  |
| 41 | 76.55 | 10.4 | 1.92286 / 20.88 |  |
| 42 | -96.35 | 5 | air |  |
| 43 | infinity | 45 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 16.38 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -38.4246 | 1.35449E-04 | 6.30816E-07 | -5.76819E-08 | 4.85972E-10 | 7.00072E-12 | -7.53663E-14 | -4.96751E-16 | 2.09991E-18 | 1.71529E-20 | -1.48557E-22 | 1.54886E-23 | 1.13311E-25 | -2.62389E-27 | -5.26786E-30 | -3.35595E-31 | 4.91953E-33 | 0 | 0 |
| 2 | 0.6905 | 2.09884E-04 | -3.20217E-07 | -4.33166E-08 | -1.88248E-10 | 1.63792E-12 | 2.70949E-14 | 9.82212E-16 | 1.41999E-17 | 6.04317E-20 | -4.19937E-21 | -6.26004E-23 | 6.34369E-25 | 1.42052E-26 | -3.29401E-28 | -6.43121E-30 | -2.66288E-32 | 2.54245E-33 | 0 |
| 23 | 2.286 | 0 | 2.64951E-06 | 0 | -6.98677E-09 | 0 | -2.94198E-13 | 0 | -6.61209E-16 | 0 | 6.89269E-20 | 0 | 6.49006E-22 | 0 | 7.84597E-25 | 0 | 1.16628E-27 | 0 | -1.42212E-30 |
| 24 | 0 | 0 | 9.9197E-06 | 0 | -1.08993E-08 | 0 | -7.46212E-13 | 0 | 3.04687E-15 | 0 | 3.6224E-20 | 0 | 4.84323E-22 | 0 | -1.05254E-25 | 0 | -3.50649E-28 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.13 | mm | 0.0813 | printed | Table 17 |
| f_2 | focal length | position 2 | 8.11 | mm | 0.0811 | printed | Table 17 |
| f_3 | focal length | position 3 | 8.17 | mm | 0.0817 | printed | Table 17 |
| f_rear | focal length of surfaces 25 to the end alone, in air |  | -333.14 | mm | 1.3 | printed | text, fU2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not give its place for this example. Examples 2 and 4 have a stop ST1 just in
  front of the lens that is here at surface 13. With the stop there the traced picture is sharp at
  every position.
- The lens makes a real image of the display inside; the front lenses enlarge it. A usual sign rule
  therefore makes the focal length negative. The patent prints its absolute value.
- Surfaces 1 and 2 have even and odd terms. The table calls the term r^n the "n-th aspheric surface
  coefficient".
- The diameter of the image circle on the display is 41.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
