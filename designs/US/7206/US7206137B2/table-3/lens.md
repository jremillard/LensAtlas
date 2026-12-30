# Telephoto lens, 17 elements, 6 mm

- lens: US7206137B2/table-3
- source: US7206137B2
- example: Table 3, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: not given
- half_field_deg: 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking optical system and
image sensing apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 6 mm, with
a half field of 8.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 8.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.712 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.515 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 35.515 | 5.135 | 1.497 / 81.61 | element 3 |
| 4 | -351.24 | 0.1 | air |  |
| 5 | 33.93 | 3.66 | 1.72916 / 54.67 | element 4 |
| 6 | 106.693 | 1 | air |  |
| 7 | 190.681 | 1.1 | 1.7725 / 49.77 | element 5, asphere |
| 8 | 10.025 | 6.192 | air |  |
| 9 | -9.809 | 1 | 1.497 / 81.61 | element 6 |
| 10 | 32.768 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 32.768 | 2.481 | 1.84666 / 23.78 | element 8 |
| 12 | -66.763 | 40.107 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 10.923 | 3.635 | 1.58913 / 61.25 | element 9, asphere |
| 15 | -28.036 | 0.01 | 1.514 / 42.83 | element 10 |
| 16 | -28.036 | 2.4 | 1.8061 / 33.27 | element 11 |
| 17 | 45.9 | 1 | air |  |
| 18 | 19.625 | 2.5 | 1.497 / 81.61 | element 12 |
| 19 | -57.497 | 8.334 | air |  |
| 20 | -6.587 | 1.2 | 1.53048 / 55.72 | element 13, asphere |
| 21 | -13.059 | 2.694 | air | asphere |
| 22 | 20.706 | 3.076 | 1.48749 / 70.44 | element 14 |
| 23 | -12.08 | 0.01 | 1.514 / 42.83 | element 15 |
| 24 | -12.08 | 2.006 | 1.80518 / 25.46 | element 16 |
| 25 | -19.021 | 1.482 | air |  |
| 26 | -25.419 | 1.56 | 1.53048 / 55.72 | element 17, asphere |
| 27 | -18.182 | 1 | air | asphere |
| 28 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.8037046E-05 | -1.2998324E-09 | -3.2660067E-09 | 3.672688E-11 | -5.9543386E-14 |
| 14 | 0 | -4.4372786E-05 | -2.0247616E-07 | 4.3913988E-09 | -6.0699374E-10 | 1.5490022E-11 |
| 20 | 0 | -3.6655741E-04 | 2.5220861E-05 | 1.7418822E-07 | -2.912675E-09 | 0 |
| 21 | 0 | -2.4718709E-04 | 2.0036043E-05 | -1.1982312E-07 | -2.0511969E-08 | 0 |
| 26 | 0 | 4.0122081E-04 | 5.3569246E-06 | -3.1021429E-07 | -2.0511969E-08 | 0 |
| 27 | 0 | 6.7276552E-04 | 1.6243678E-05 | -1.2561839E-06 | -6.7194647E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 21, 25 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
