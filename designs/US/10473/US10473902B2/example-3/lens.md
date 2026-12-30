# Projection zoom lens, 20 elements, 8.05 to 8.121 mm, f/1.9

- lens: US10473902B2/example-3
- source: US10473902B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.05 to 8.121
- f_number: 1.9
- half_field_deg: 68 to 68.26
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 20 elements with 8 aspheric surfaces. The focal length is 8.05 to 8.121
mm at f/1.9, with a half field of 68 to 68.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d12 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.05 | 1.9 | 68 | 14.486 | 30.021 | 7.109 | 46 | 900 |
| 2 | 8 | 1.9 | 67.8 | 14.96 | 30.207 | 7.095 | 45.354 | 600 |
| 3 | 8.121 | 1.9 | 68.26 | 13.867 | 29.774 | 7.124 | 46.851 | 3000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.2755 | 5.3 | 1.5094 / 56.6 | asphere |
| 2 | 116.611 | d2 | air | asphere |
| 3 | 60.308 | 3.5 | 1.83481 / 42.73 |  |
| 4 | 29.748 | 15.933 | air |  |
| 5 | 56.986 | 3.2 | 1.83481 / 42.73 |  |
| 6 | 23.377 | d6 | air |  |
| 7 | -28.023 | 3.2 | 1.83481 / 42.73 |  |
| 8 | -274.34 | d8 | air |  |
| 9 | -120.439 | 14.27 | 1.8061 / 33.27 |  |
| 10 | -43.472 | 0.2 | air |  |
| 11 | 133.02 | 10.02 | 1.804 / 46.58 |  |
| 12 | -132.613 | d12 | air |  |
| 13 | 30.098 | 9.37 | 1.497 / 81.54 |  |
| 14 | -133.237 | 0.757 | air |  |
| 15 | 113.136 | 2.47 | 1.8061 / 40.73 | asphere |
| 16 | 25.392 | 4.393 | air | asphere |
| 17 | 43.645 | 16.06 | 1.437 / 95.1 |  |
| 18 | -24.715 | 0.2 | air |  |
| 19 | -27.4333 | 1.7 | 1.90366 / 31.32 |  |
| 20 | 110.97 | 0.2 | air |  |
| 21 | 75.198 | 12.3 | 1.437 / 95.1 |  |
| 22 | -38.205 | 53 | air |  |
| 23 | 390.257 | 11.07 | 1.58313 / 59.38 | asphere |
| 24 | -63.982 | 70.573 | air | asphere |
| 25 | 115.399 | 9.66 | 1.92286 / 20.88 |  |
| 26 | -2450.857 | 75 | air |  |
| 27 | 71.286 | 3.8 | 1.58313 / 59.38 | asphere |
| 28 | 40.35 | 9.215 | air | asphere |
| 29 | 821.032 | 4.49 | 1.85548 / 24.8 |  |
| 30 | -116.494 | 52.433 | air |  |
| 31 | 87.47 | 7.44 | 1.497 / 81.54 |  |
| 32 | -54.659 | 0.2 | air |  |
| 33 | 90.47 | 4.46 | 1.497 / 81.54 |  |
| 34 | -157.905 | 1.344 | air |  |
| 35 | -72.58 | 1.7 | 1.71736 / 29.52 |  |
| 36 | 46.538 | 2.094 | air |  |
| 37 | 120.995 | 3.98 | 1.59282 / 68.63 |  |
| 38 | -118.57 | 41.642 | air |  |
| 39 | 744.044 | 6.62 | 1.92286 / 20.88 |  |
| 40 | -74.334 | 8 | air |  |
| 41 | infinity | 44.747 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | 7.829 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -42.8278 | 2.99151E-03 | 5.24169E-05 | 1.82608E-06 | -5.7329E-08 | 3.90383E-10 | 4.27347E-12 | -2.58363E-14 | -2.62138E-16 | -1.06813E-18 | -2.97584E-21 | 1.91419E-23 | 3.91878E-24 | 7.17515E-26 | -2.97684E-28 | 1.21262E-30 | -4.09559E-32 | -3.97769E-34 | -1.04966E-35 | 1.69472E-38 |
| 2 | 3.2515 | 6.22393E-03 | 1.74702E-04 | -1.40927E-07 | -9.18305E-09 | -9.27421E-11 | -8.33616E-12 | -1.61154E-13 | -2.02369E-15 | -1.66129E-17 | 2.4616E-20 | 6.3368E-21 | 1.86473E-22 | 3.61798E-24 | 5.2352E-26 | 6.76081E-28 | 5.51894E-30 | -5.34921E-32 | -4.81208E-33 | -1.73599E-34 |
| 15 | 33.9909 | 0 | 0 | -5.52224E-06 | 0 | -7.90378E-09 | 0 | -1.00488E-11 | 0 | -4.60473E-14 | 0 | 2.41467E-17 | 0 | 2.89333E-26 | 0 | 9.89186E-22 | 0 | -1.02945E-23 | 0 | 1.37138E-26 |
| 16 | -0.1016 | 0 | 0 | 2.57922E-07 | 0 | 1.70243E-09 | 0 | -1.36608E-11 | 0 | 1.26104E-14 | 0 | 3.16673E-17 | 0 | 2.89333E-26 | 0 | 4.59111E-21 | 0 | -4.87339E-23 | 0 | 9.61349E-26 |
| 23 | 41 | 0 | 0 | 3.69652E-07 | 0 | -1.46599E-09 | 0 | -2.60121E-13 | 0 | 3.65397E-16 | 0 | 1.12677E-19 | 0 | -9.80852E-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | -1.5478 | 0 | 0 | 3.20852E-06 | 0 | -2.82889E-09 | 0 | 3.10088E-13 | 0 | 3.01709E-16 | 0 | 6.96237E-21 | 0 | -4.8602E-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | -5.908 | 0 | 0 | 1.18426E-05 | 0 | -8.18472E-09 | 0 | 4.38177E-12 | 0 | -1.72338E-15 | 0 | -4.53844E-20 | 0 | 1.72979E-36 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | -0.4736 | 0 | 0 | 1.1068E-05 | 0 | -6.35575E-09 | 0 | 2.07672E-12 | 0 | -1.53928E-15 | 0 | 6.13103E-20 | 0 | -5.3096E-37 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0805 | printed | Table 9 |
| f_2 | focal length | position 2 | 8 | mm | 0.08 | printed | Table 9 |
| f_3 | focal length | position 3 | 8.121 | mm | 0.0812 | printed | Table 9 |
| f_rear | focal length of surfaces 25 to the end alone, in air |  | -570.06 | mm | 2.3 | printed | text, fU2 |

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
- The diameter of the image circle on the display is 40 mm.
- The table prints the glass of the lenses at surfaces 31 and 33 as 1.43875 / 94.93. With it the
  focal length is 5 % too long and the image lies 13 mm too far away. With 1.497 / 81.54 for both, a
  glass the table uses elsewhere, three printed numbers come out at once: the focal length, the
  image distance (within 0.02 mm) and the focal length of the rear group (-569.8 mm; the text prints
  -570.06).
- The table was read by an AI from the text of the patent and traced before it was taken.
