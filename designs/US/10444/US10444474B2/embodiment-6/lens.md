# Miniature camera lens, 9 elements, 7.353 mm, f/1.2

- lens: US10444474B2/embodiment-6
- source: US10444474B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.353
- f_number: 1.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 9 elements and 16 aspheric surfaces. The focal length is 7.353 mm at
f/1.2, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.9835 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9075617 | 3.214 | 1.544 / 55.96 | element 1, asphere |
| 2 | 6.925415043 | 18.126 | air | asphere |
| 3 | -15.28352775 | 10 | 1.544 / 55.96 | element 2, asphere |
| 4 | -12.92832646 | 1.097 | air | asphere |
| 5 | 15.06441645 | 6.171 | 1.544 / 55.96 | element 3, asphere |
| 6 | -94.85564658 | 0.373 | air | asphere |
| 7 | infinity | 3.967 | air |  |
| 8 | 13.2312653 | 1.426 | 1.661 / 20.4 | element 4, asphere |
| 9 | 6.536072626 | 1.261 | air | asphere |
| 10 | 11.72773733 | 7.05 | 1.544 / 55.96 | element 5, asphere |
| 11 | -15.11697129 | 0.05 | air | asphere |
| 12 | -20.33731539 | 1.378 | 1.661 / 20.4 | element 6, asphere |
| 13 | 36.85459385 | 0.967 | air | asphere |
| 14 | 11.66567627 | 3.829 | 1.544 / 55.96 | element 7, asphere |
| 15 | 24.53000752 | 1.116 | air | asphere |
| 16 | 11.07671935 | 2.218 | 1.544 / 55.96 | element 8, asphere |
| 17 | 15.94484917 | 0.5 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 | element 9 |
| 19 | infinity | 2.065 | air |  |
| 20 | infinity | -0.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.903833 | 1.730627E-05 | -1.001672E-07 | 3.243862E-10 | -2.879641E-13 |
| 2 | -0.6284402 | -2.971559E-05 | -3.967353E-07 | -1.574672E-09 | -1.545706E-11 |
| 3 | -0.1060348 | -3.479391E-05 | 5.752757E-07 | -4.24389E-09 | 2.231149E-11 |
| 4 | -0.5108237 | 6.552243E-05 | -1.49439E-07 | 5.958865E-10 | 1.613342E-12 |
| 5 | -0.2671403 | 3.704974E-05 | -5.145991E-08 | -1.654385E-09 | 2.488785E-12 |
| 6 | 39.24666 | -8.231106E-06 | -1.970678E-07 | 8.403642E-10 | 1.872257E-12 |
| 8 | -4.409373 | -1.719753E-04 | -1.126433E-06 | -2.638073E-08 | 4.432152E-10 |
| 9 | -0.5023494 | -7.265707E-04 | 2.790998E-06 | -6.607737E-08 | 4.919844E-10 |
| 10 | -0.7476458 | -2.044166E-04 | 1.251767E-06 | 1.124577E-08 | -2.167425E-10 |
| 11 | 0.0402021 | -2.052647E-04 | 1.087788E-06 | 4.670362E-08 | -6.646516E-10 |
| 12 | -20.98997 | -8.231208E-05 | -2.301963E-07 | -6.810348E-09 | -3.517111E-10 |
| 13 | 16.0636 | 9.706853E-05 | 4.684983E-06 | -3.103645E-08 | -5.300518E-10 |
| 14 | -6.602454 | -3.92E-05 | 8.821735E-07 | 1.703334E-08 | -4.963404E-11 |
| 15 | -33.51592 | -6.044105E-04 | 2.425457E-06 | -6.16851E-09 | 6.724603E-10 |
| 16 | 0.1864447 | -1.458535E-03 | 5.757181E-06 | 3.246285E-08 | -1.073703E-10 |
| 17 | -9.214718 | -7.126849E-04 | -4.195083E-06 | 1.068011E-07 | -4.485247E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3531 | mm | 0.0294 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
