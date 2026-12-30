# Miniature camera lens, 4 elements, 1.05 mm, f/2.07

- lens: US11333843B2/embodiment-4
- source: US11333843B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.07
- half_field_deg: 38.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.04 mm at
f/2.07, with a half field of 38.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.015 | air | stop |
| 2 | 0.654 | 0.321 | 1.54 / 56 | element 1, asphere |
| 3 | -1.299 | 0.08 | air | asphere |
| 4 | -0.296 | 0.138 | 1.64 / 22.46 | element 2, asphere |
| 5 | -0.563 | 0.02 | air | asphere |
| 6 | -2.616 | 0.16 | 1.54 / 56 | element 3, asphere |
| 7 | -0.557 | 0.02 | air | asphere |
| 8 | 0.523 | 0.15 | 1.64 / 22.46 | element 4, asphere |
| 9 | 0.372 | 0.383 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.255 | 3.3108E+00 | -2.6152E+01 | 3.5287E+02 | -8.9066E+03 | 7.9421E+04 | -3.1714E+05 | -1.0449E+06 |
| 3 | 7.3889 | -5.1378E+00 | 1.7969E+01 | -1.1454E+03 | 1.3667E+04 | -8.2495E+04 | 2.5927E+05 | 2.0489E+05 |
| 4 | -0.59214 | -4.1384E+00 | 1.3341E+02 | -1.7624E+03 | 1.5536E+04 | -7.7439E+04 | 2.3293E+05 | 2.7521E+05 |
| 5 | -0.11041 | -4.7337E+00 | 1.1921E+02 | -1.2998E+03 | 8.6641E+03 | -3.3753E+04 | 5.2237E+04 | 7.7114E+03 |
| 6 | 48.19 | 2.8157E+00 | -2.6086E+01 | 1.5241E+02 | -4.5109E+03 | 5.0996E+04 | -2.9107E+05 | 4.7105E+05 |
| 7 | -3.2152 | 5.7483E+00 | -7.8456E+01 | 8.3278E+02 | -5.0816E+03 | 1.4085E+04 | -4.7591E+03 | -3.4571E+04 |
| 8 | -13.414 | 2.0824E-01 | -7.4728E+01 | 8.7057E+02 | -4.7886E+03 | 1.3223E+04 | -1.2874E+04 | -8.5541E+03 |
| 9 | -4.9119 | -4.1102E+00 | 1.6484E+01 | -3.9907E+01 | 3.3662E+01 | 6.7877E+01 | -1.5392E+02 | -7.0895E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.0163 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.053 mm, 1.3 % above the printed 1.04 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
