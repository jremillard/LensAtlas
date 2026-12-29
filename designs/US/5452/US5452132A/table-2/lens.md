# Projection lens for a television tube, 85.24 mm, F/1.0906

- lens: US5452132A/table-2
- source: US5452132A
- example: Tables 2A, 2B and 2C, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.2421
- f_number: 1.0906
- half_field_deg: 35.9962
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Samsung, from the patent "Projection lens system for rear type
projection television". It throws the picture of a bright one-color tube on a large screen. It has
only five lenses, and nearly all surfaces are aspheres. It is made for flat cabinets, so the field
is wide. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9962 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.649 | 6.2733 | 1.492 / 57.1 | asphere |
| 2 | 62.757 | 25.5832 | air | asphere |
| 3 | 69.517 | 23.2048 | 1.589 / 61.3 | asphere |
| 4 | -168.687 | 3.4086 | air | asphere |
| 5 | -186.096 | 5.5 | 1.722 / 29.2 | asphere |
| 6 | 84.438 | 2.1929 | air | asphere |
| 7 | 77.691 | 19.7612 | 1.639 / 55.5 | asphere |
| 8 | -91.92 | 46.8604 | air | asphere |
| 9 | -44.257 | 4.1368 | 1.492 / 57.1 | asphere |
| 10 | -45.935 | 8.8365 | 1.492 | cooling liquid, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.686839 | 2.01735E-06 | -2.86241E-09 | 9.37862E-13 | -1.05142E-16 | 4.27249E-21 | 7.95821E-25 | -3.80606E-28 | 1.33889E-32 | -5.74167E-36 |
| 2 | -0.787194 | -8.60441E-07 | -1.28347E-09 | 4.84851E-13 | 1.08827E-18 | -5.26979E-21 | -1.88949E-24 | 1.81954E-29 | 9.08326E-31 | 3.16534E-35 |
| 3 | -0.833697 | -1.26013E-07 | 6.0529E-10 | -2.75671E-13 | -7.79131E-17 | 2.97542E-20 | 1.63383E-23 | 4.14328E-27 | -9.19002E-31 | -1.68818E-33 |
| 4 | 1.6864 | -4.19796E-07 | 3.65537E-10 | -3.20485E-13 | 4.59626E-18 | 4.77953E-20 | 1.87205E-23 | -1.87262E-27 | -4.30929E-30 | -5.84924E-34 |
| 5 | 10.755186 | -2.96247E-07 | -3.06275E-11 | 3.72121E-14 | 3.08526E-17 | 8.84039E-20 | -4.61502E-23 | 3.05043E-28 | 7.23419E-31 | -2.64989E-33 |
| 6 | -11.49611 | 8.10129E-07 | 3.02094E-10 | 6.64596E-14 | -1.85409E-17 | -1.50415E-19 | 1.3765E-22 | 3.98938E-26 | -2.96067E-31 | -2.75205E-32 |
| 7 | -10.392329 | 5.42234E-07 | 7.88177E-11 | 1.85804E-15 | 1.38971E-17 | -1.79738E-19 | 9.63029E-23 | 2.38885E-27 | -3.54632E-30 | 1.34452E-33 |
| 8 | -0.032941 | -1.503E-07 | 1.34846E-10 | -1.16231E-13 | -2.17359E-17 | 4.1557E-20 | -4.2968E-23 | -1.86933E-26 | 4.1233E-30 | 3.93701E-33 |
| 9 | -0.39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -0.59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.2421 | mm | 0.26 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last distance is the cooling liquid between the last lens and the tube. The patent does not
  print its index and says that it is nearly that of the last lens, so 1.492 is used. With it the
  printed focal length comes out.
- The table ends in the liquid. The glass of the tube is not in it, so the place of the image cannot
  be compared. The object is taken at infinity, the patent prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
