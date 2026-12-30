# Miniature camera lens, 3 elements, 1.311 mm, f/2

- lens: US9733452B2/embodiment-3
- source: US9733452B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.311
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 3 elements and 6 aspheric surfaces. The focal length is 1.311 mm at f/2,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | -0.001 | air | stop |
| 3 | 1.424 | 0.547 | 1.544 / 56 | element 1, asphere |
| 4 | -0.69 | 0.203 | air | asphere |
| 5 | -0.257 | 0.236 | 1.651 / 21.5 | element 2, asphere |
| 6 | -0.463 | 0.03 | air | asphere |
| 7 | 0.701 | 0.345 | 1.544 / 56 | element 3, asphere |
| 8 | 1.091 | 0.12 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.167 |  |
| 10 | infinity | 0.13 | air |  |
| 11 | infinity | 0.4 | 1.517 / 64.167 |  |
| 12 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.7206 | -7.4912E-01 | 3.0527E+00 | -1.5457E+02 | 2.2136E+03 | -1.8019E+04 | 5.5048E+04 |
| 4 | -0.10243 | -3.7511E-01 | -5.9026E+00 | -2.8241E+00 | 4.9721E+02 | -2.755E+03 | 4.1785E+03 |
| 5 | -2.3651 | -3.705E+00 | 2.8943E+00 | 2.3647E+02 | -1.1944E+03 | 1.4902E+03 | 9.2168E+02 |
| 6 | -4.8653 | -2.79E+00 | 1.2612E+01 | -2.9967E+01 | 1.9981E+02 | -7.0722E+02 | 8.0447E+02 |
| 7 | -0.22993 | -2.0212E+00 | 8.5377E-01 | 1.1985E+01 | -6.5153E+01 | 1.2959E+02 | -9.8792E+01 |
| 8 | -0.59393 | -5.9987E-01 | 2.1012E-01 | -3.8023E-01 | 3.7351E-01 | -2.375E-02 | -2.224E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.311 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
