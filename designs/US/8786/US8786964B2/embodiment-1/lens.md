# Miniature camera lens, 3 elements, 2.14 mm, f/2.7

- lens: US8786964B2/embodiment-1
- source: US8786964B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.7
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.14 mm at f/2.7, with a half field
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
| 1 | infinity | -0.097 | air | stop |
| 2 | 0.717 | 0.357 | 1.544 / 55.9 | element 1, asphere |
| 3 | -47.081 | 0.112 | air | asphere |
| 4 | -2.04 | 0.269 | 1.65 / 21.4 | element 2, asphere |
| 5 | 24.027 | 0.236 | air | asphere |
| 6 | -28.927 | 0.893 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.281 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27501 | -2.6574E-01 | 3.8086E+00 | -1.8294E+01 | 1.5695E+01 | -3.125E-02 | 0 | 0 |
| 3 | 3 | -1.3898E-01 | -1.3642E+00 | 2.0832E+01 | -1.4617E+02 | 6.4544E-07 | 0 | 0 |
| 4 | -19.468 | -1.8865E-03 | 1.0293E+00 | -2.8485E+01 | 3.4103E+02 | -1.5344E+03 | 0 | 0 |
| 5 | -1 | 3.6947E-01 | 2.3228E+00 | 4.6371E+00 | -1.1036E+01 | 1.2727E+01 | 0 | 0 |
| 6 | -1 | -9.9412E-01 | 2.3263E-01 | 2.5712E+00 | -8.0468E+00 | -6.4098E+01 | 6.1239E+01 | 4.3197E+02 |
| 7 | -6.4419 | -2.5102E-01 | 7.1398E-02 | -1.3453E-01 | 8.9886E-02 | -3.4187E-02 | -3.0221E-02 | 1.9014E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
