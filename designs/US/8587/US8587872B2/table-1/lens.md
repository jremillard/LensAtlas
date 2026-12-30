# Small projection lens, 9.66 mm

- lens: US8587872B2/table-1
- source: US8587872B2
- example: Tables 1 and 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for pocket projectors by Young Optics, traced from the screen to the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -341.635843 | 0.75 | 1.707979 / 50.2746 | element 1 |
| 2 | 5.664991 | 0.576041 | air |  |
| 3 | 17.346865 | 1.335434 | 1.89303 / 31.3339 | element 2 |
| 4 | -15.284495 | 0.154126 | air |  |
| 5 | 4.492318 | 1.46995 | 1.882997 / 40.7651 | element 3 |
| 6 | -90.177079 | 0.028946 | air |  |
| 7 | infinity | 0.384792 | air | stop |
| 8 | -39.098123 | 0.75 | 1.92286 / 18.8969 | element 4 |
| 9 | 4.040811 | 0.990438 | air |  |
| 10 | -4.852605 | 1.236205 | 1.826774 / 43.6074 | element 5, asphere |
| 11 | -3.308809 | 5.65707 | air | asphere |
| 12 | -19.85473 | 1.683904 | 1.834 / 37.2 | element 6 |
| 13 | -11.665049 | 0.1 | air |  |
| 14 | -27.739016 | 1.714693 | 1.834 / 37.2 | element 7 |
| 15 | -13 | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.508469 / 61.1878 | cover glass |
| 17 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -7.65E-03 | 1.33E-03 | -1.77E-03 | 5.49E-04 | -8.38E-05 |
| 11 | 0 | -2.21E-03 | 3.84E-04 | -3.74E-04 | 7.85E-05 | -8.65E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.306 | mm | 0.12 | printed | last thickness; the paraxial place for a screen at infinity |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number for this lens. The focal length of the table is
  9.660 mm.
- The distance of the screen is not given, so the file has the screen at infinity. A screen at about
  1.1 m would put the image exactly on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
