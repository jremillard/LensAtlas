# Camera lens, 6 elements, 14.3 mm, f/2.45

- lens: US9612419B2/embodiment-1
- source: US9612419B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.3
- f_number: 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 6
elements and 4 aspheric surfaces. The focal length is 14.3 mm at f/2.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.314 | 1.191 | 1.55 / 95 | element 1 |
| 2 | 5.695 | 1.401 | air | asphere |
| 3 | 9.946 | 1.568 | 1.83 / 35.3 | element 2 |
| 4 | 15.921 | 2.593 | air |  |
| 5 | infinity | 2.311 | air | stop |
| 6 | -7.341 | 0.99 | 1.91 / 29.1 | element 3 |
| 7 | -11.703 | 0.292 | air | asphere |
| 8 | -60.048 | 3.892 | 1.95 / 45 | element 4 |
| 9 | -11.539 | 3.208 | air |  |
| 10 | -8.661 | 0.797 | 1.71 / 17 | element 5 |
| 11 | -13.517 | 0.299 | air |  |
| 12 | -186.849 | 5.652 | 1.55 / 87 | element 6, asphere |
| 13 | -9.395 | 19.77 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.924 | 3.62E-04 | 2.199E-06 | 8.653E-08 | -1.538E-09 | -1.146E-11 |
| 7 | 0 | -2.705E-05 | -5.93E-08 | -1.315E-07 | 4.077E-09 | 0 |
| 12 | 0 | -7.183E-05 | 4.125E-07 | -4.786E-09 | 4.825E-11 | -3.611E-13 |
| 13 | -0.244 | 7.724E-05 | 1.766E-07 | 4.445E-09 | -2.416E-11 | 3.417E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Not sharp as printed: 0.19 mm blur on the axis, while the patent says that the longitudinal
  aberration stays within 0.03 mm. The formula has k + 1, so K is the printed k. With K = -0.51
  instead of -0.244 at surface 13 the blur would be 2 um, so this number or a term of this surface
  is probably misprinted; no single changed digit gives it, so the printed numbers stay.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
