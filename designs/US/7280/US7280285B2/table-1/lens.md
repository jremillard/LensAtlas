# Projection lens, 9 elements, 1 mm

- lens: US7280285B2/table-1
- source: US7280285B2
- example: Table 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujinon Corporation from the patent "Projection lens and projection display
device using the same". It has 9 elements and 4 aspheric surfaces. The focal length is 1 mm, with a
half field of 44.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.385 | 0.362 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 7.916 | 0.317 | air | asphere |
| 3 | 3.608 | 0.208 | 1.80518 / 25.4 | element 2 |
| 4 | 1.905 | 0.966 | air |  |
| 5 | -23.462 | 0.176 | 1.51633 / 64.1 | element 3 |
| 6 | 2.5 | 4.144 | air |  |
| 7 | infinity | 0.679 | air | stop |
| 8 | 3.061 | 0.36 | 1.84666 / 23.8 | element 4 |
| 9 | 19.069 | 1.63 | air |  |
| 10 | -5.337 | 0.136 | 1.49018 / 57.8 | element 5, asphere |
| 11 | -4.774 | 0.091 | air | asphere |
| 12 | -14.121 | 0.411 | 1.51633 / 64.1 | element 6 |
| 13 | -2.114 | 0.091 | 1.7847 / 26.3 | element 7 |
| 14 | 2.71 | 0.752 | 1.497 / 81.6 | element 8 |
| 15 | -2.652 | 0.018 | air |  |
| 16 | 4.887 | 0.798 | 1.497 / 81.6 | element 9 |
| 17 | -2.798 | 0.78 | air |  |
| 18 | infinity | 3.122 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.8825237 | 1.9720744E-02 | -2.3931505E-03 | 2.487365E-04 | -1.2707376E-05 |
| 2 | 0.043172 | 1.4720878E-02 | -2.1211266E-03 | 1.0629315E-04 | -2.8746961E-06 |
| 10 | 0.5103471 | 2.2200056E-02 | -3.7150194E-03 | 3.4031675E-04 | 1.6482618E-05 |
| 11 | 8.5647647 | 6.7276717E-02 | 4.6687338E-03 | -2.2320421E-04 | -1.4655263E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
