# Camera lens, 5 elements, 27 mm

- lens: US12681266B2/table-7
- source: US12681266B2
- example: Fourth embodiment (Table 7), in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 5 elements and 8 aspheric surfaces. The focal length is 27 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.7768 | 2 | 1.497 / 81.6 | element 1 |
| 3 | 34.528 | 2.87 | air |  |
| 4 | -8.0313 | 1.322 | 1.639 / 23.5 | element 2, asphere |
| 5 | 15.0265 | 0.5 | air | asphere |
| 6 | -30.1374 | 1 | 1.544 / 56 | element 3, asphere |
| 7 | 55.3761 | 1.044 | air | asphere |
| 8 | -89.2355 | 0.8 | 1.661 / 20.4 | element 4, asphere |
| 9 | -9.2015 | 0.139 | air | asphere |
| 10 | -13.8374 | 1 | 1.535 / 55.7 | element 5, asphere |
| 11 | -15.4629 | 10 | air | asphere |
| 12 | infinity | 0.21 | 1.518 / 64.2 |  |
| 13 | infinity | 3.975 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 3.28 | 6.71E-04 | 7.14E-05 | 2.56E-05 | 3.37E-06 | -6.74E-07 | -1.65E-07 | 2.56E-08 |
| 5 | 10.4 | -6.01E-04 | 6.67E-04 | -2.28E-05 | 2.86E-06 | 4.38E-06 | 1.09E-06 | -2.43E-07 |
| 6 | 8.71 | -4.2E-05 | 1.35E-05 | 3.84E-06 | 3.28E-08 | -1.37E-08 | -4.37E-08 | 0 |
| 7 | -61 | -4.18E-05 | 1.42E-05 | 3.39E-06 | 6.46E-07 | -1.66E-07 | -4.15E-08 | 0 |
| 8 | 0 | -2.06E-03 | 2.82E-03 | -9.11E-04 | 4.6E-04 | -1.16E-04 | 1.66E-05 | -6.94E-07 |
| 9 | 18.8 | -5.19E-04 | 1.8E-03 | -7.19E-05 | 3.02E-04 | -1.37E-04 | 3.02E-05 | -2.02E-06 |
| 10 | 45.6 | -1.12E-02 | -3.82E-04 | 4.7E-04 | -8.75E-05 | 1.5E-05 | -5.86E-06 | -4.42E-07 |
| 11 | 0 | -8.87E-03 | 4.61E-04 | -5.3E-04 | 2.23E-04 | -2.67E-05 | -5.36E-06 | 9.39E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -4.41E-09 | 5.4E-10 |
| 5 | -2.36E-07 | 4.27E-08 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.22E-07 | 7.56E-09 |
| 9 | -8.31E-08 | 2.39E-08 |
| 10 | 4.68E-07 | -1.05E-08 |
| 11 | 1.55E-07 | -2.65E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the first lens has a free radius of 3.0, cut to 2.3 in the short direction. The F-number
  is not in the text. The field is the printed radius of the image.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
