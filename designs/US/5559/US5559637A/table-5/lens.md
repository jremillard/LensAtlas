# Optics of a virtual-reality helmet with an intermediate picture, 7 plastic lenses, field 70 degrees, f = 12.7 mm

- lens: US5559637A/table-5
- source: US5559637A
- example: Table 5, Example 5
- type: eyepiece
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.2
- half_field_deg: 35.0
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece with a relay by Corning for a helmet display. The table runs from the eye to the small
screen. 7 lenses of acrylic and styrene form a first picture near the thick field lens and carry it
on to the screen. A thick lens with a wavy aspheric form next to the screen flattens the picture
without a strong negative lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the e line (546.1 nm). The patent names acrylic and styrene only; 1.49354 and
  1.59529 are used, with which the printed focal lengths follow.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.2 | air | pupil of the eye, stop |
| 2 | -39.0498 | 9 | 1.49354 / 57.2 | ACRYLIC |
| 3 | -17.9894 | 45.95952 | air | asphere |
| 4 | 282.1433 | 10.56 | 1.49354 / 57.2 | ACRYLIC |
| 5 | -87.4037 | 0.192 | air | asphere |
| 6 | 282.1433 | 10.56 | 1.49354 / 57.2 | ACRYLIC |
| 7 | -87.4037 | 87.42074 | air | asphere |
| 8 | 120.0007 | 6 | 1.49354 / 57.2 | ACRYLIC |
| 9 | -24.1565 | 0.17199 | air | asphere |
| 10 | 42.5859 | 6 | 1.49354 / 57.2 | ACRYLIC |
| 11 | -16.7302 | 0.5 | air | asphere |
| 12 | -12.69 | 2.5 | 1.59529 / 30.9 | STYRENE, asphere |
| 13 | -51.5704 | 16.33042 | air |  |
| 14 | 12.3395 | 7 | 1.49354 / 57.2 | ACRYLIC, asphere |
| 15 | -27.4252 | 7.35972 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.5767E-05 | -3.981E-07 | 9.6546E-11 | 6.528E-12 | -1.8338E-14 | 1.4217E-17 |
| 5 | 3 | -4.0266E-06 | 3.7251E-09 | 1.6823E-12 | -2.7119E-15 | -1.6179E-18 | 2.1053E-21 |
| 7 | 3 | -4.0266E-06 | 3.7251E-09 | 1.6823E-12 | -2.7119E-15 | -1.6179E-18 | 2.1053E-21 |
| 9 | 0 | 5.1088E-05 | -2.5708E-07 | 9.0072E-10 | -8.1972E-12 | 1.3515E-13 | 7.791E-15 |
| 11 | -3 | -1.1979E-05 | -3.3923E-08 | 2.3905E-08 | -3.3927E-10 | -7.8411E-12 | 8.1855E-14 |
| 12 | 0 | 1.6472E-04 | 4.4818E-07 | -8.3847E-09 | 3.6895E-10 | -1.4279E-11 | 1.0703E-13 |
| 14 | 0 | -1.8438E-04 | -9.9513E-08 | -2.6028E-09 | -1.0879E-11 | 9.1252E-14 | 3.9037E-16 |
| 15 | 4.9135 | 6.3732E-04 | -4.8046E-06 | 6.9076E-09 | 3.2987E-11 | 3.7699E-13 | -1.5267E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -12.6994 | mm | 0.0508 | printed | below the table |
| length | distance from the eye to the screen |  | 228.754 | mm | 0.915 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
