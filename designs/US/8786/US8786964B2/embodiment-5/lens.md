# Miniature camera lens, 3 elements, 2.14 mm, f/2.8

- lens: US8786964B2/embodiment-5
- source: US8786964B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.14 mm at f/2.8, with a half field
of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.077 | air | stop |
| 2 | 0.744 | 0.373 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.064 | 0.047 | air | asphere |
| 4 | -1.949 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 43.745 | 0.399 | air | asphere |
| 6 | -18.07 | 0.635 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.998 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.42473 | -2.0496E-01 | 2.1503E+00 | -1.7662E+01 | 2.2628E+01 | -1.9257E+01 | -1.2755E-06 | 0 |
| 3 | -30 | -7.9667E-01 | -6.0912E+00 | 8.7562E+01 | -2.4911E+02 | -2.7066E+02 | 1.697E-06 | 0 |
| 4 | 1.1896 | -6.6702E-01 | 1.027E+01 | -4.8091E+01 | 4.1658E+02 | -1.5206E+03 | -9.282E-07 | 0 |
| 5 | -1 | 4.3515E-01 | 3.9313E+00 | 2.7115E+00 | 4.083E+01 | -1.1475E+02 | 1.4162E-06 | 0 |
| 6 | -1 | -9.1762E-01 | -3.0202E+00 | 1.3961E+01 | -1.2014E+01 | -1.293E+02 | 5.692E+00 | 7.1613E+02 |
| 7 | -1.7997 | -5.1024E-01 | 2.7337E-01 | -2.8671E-01 | 1.7003E-01 | 6.7191E-02 | -4.3943E-01 | 2.6438E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
