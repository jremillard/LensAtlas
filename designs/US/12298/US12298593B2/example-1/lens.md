# Wide-angle lens, 12 elements, 20.1396 mm, f/1.85813

- lens: US12298593B2/example-1
- source: US12298593B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.1396
- f_number: 1.85813
- half_field_deg: 48.4707
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon from a patent on optical systems with two focusing groups. It has 12
elements and 5 aspheric surfaces. The focal length is 20.1396 mm at f/1.85813, with a half field of
48.4707 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d11 | d15 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.1396 | infinity | 1.85813 | 48.4707 | 6.6882 | 4.1566 | 7.3258 | 3.5287 |
| 2 | not given | 86.0518 | not given | not given | 3.2619 | 7.5829 | 5.5189 | 5.3356 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85 | 2.7 | 1.744 / 44.8 | element 1 |
| 2 | 25.0533 | 9.4392 | air |  |
| 3 | 54.7416 | 2 | 1.58887 / 61.13 | element 2 |
| 4 | 18.4256 | 10.7082 | air | asphere |
| 5 | 516.864 | 3.7787 | 1.903658 / 31.31 | element 3 |
| 6 | -114.1419 | 3.537 | air |  |
| 7 | -50.2377 | 2 | 1.62004 / 36.4 | element 4 |
| 8 | 30.6947 | 10.4006 | 1.8515 / 40.78 | element 5 |
| 9 | -261.5465 | 0.2 | air |  |
| 10 | 41.0143 | 5.7649 | 1.8515 / 40.78 | element 6 |
| 11 | -317.4121 | d11 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 56.6941 | 4.155 | 1.49782 / 82.57 | element 7 |
| 14 | -64.4398 | 1.2 | 1.80809 / 22.74 | element 8 |
| 15 | 364.1222 | d15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -38.5516 | 1.4869 | 1.860999 / 37.1 | element 9, asphere |
| 18 | -43.3477 | 1.393 | air | asphere |
| 19 | 54.9022 | 6.5932 | 1.49782 / 82.57 | element 10 |
| 20 | -18.1086 | d20 | air |  |
| 21 | -26.4619 | 1.4 | 1.68948 / 31.02 | element 11, asphere |
| 22 | 48.9165 | 2.3305 | air |  |
| 23 | 39.3225 | 3.4184 | 1.832199 / 40.1 | element 12, asphere |
| 24 | infinity | 17.1751 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.13 | filter |
| 26 | infinity | 0.9931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 8.15384E-06 | -6.41018E-09 | 3.11521E-11 | -7.69764E-14 | 6.7523E-17 |
| 17 | -1 | -3.75535E-05 | 4.12683E-08 | 9.7735E-10 | -1.51945E-11 | 2.4817E-14 |
| 18 | 0 | 7.81937E-06 | 1.19209E-07 | 1.46234E-09 | -1.69623E-11 | 5.0939E-14 |
| 21 | 0.5918 | 1.17009E-04 | -7.89642E-07 | 5.72645E-09 | -2.68019E-11 | 5.5035E-14 |
| 23 | 0 | -7.49387E-05 | 4.05516E-07 | -2.44584E-09 | 8.81114E-12 | -1.4105E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.1396 | mm | 0.0806 | printed | lens table of Example 1 in text.md |
| m | magnification | position 2 | -0.1886 |  | 0.002 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
