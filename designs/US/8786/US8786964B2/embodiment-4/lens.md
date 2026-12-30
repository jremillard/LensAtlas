# Miniature camera lens, 3 elements, 2.32 mm, f/2.8

- lens: US8786964B2/embodiment-4
- source: US8786964B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.32 mm at f/2.8, with a half field
of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.121 | air | stop |
| 2 | 0.686 | 0.447 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.288 | 0.153 | air | asphere |
| 4 | -2.324 | 0.357 | 1.64 / 23.3 | element 2, asphere |
| 5 | 38.986 | 0.166 | air | asphere |
| 6 | -81.037 | 0.944 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.887 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10746 | -1.8523E-01 | 3.4838E+00 | -1.7857E+01 | 3.1795E+01 | -3.1247E-02 | 0 | 0 |
| 3 | 0.025295 | -1.4478E-01 | 4.3885E-01 | -3.8654E+00 | -9.6032E+01 | 5.2353E-08 | 0 | 0 |
| 4 | -21.909 | -7.5315E-01 | -3.2259E+00 | 1.3873E+01 | 6.291E+01 | -1.5344E+03 | 0 | 0 |
| 5 | -1 | -4.0844E-01 | 2.6321E+00 | -1.861E-01 | -9.123E+00 | 2.2304E+01 | 0 | 0 |
| 6 | -1 | -1.0472E+00 | 1.0981E+00 | -3.4583E-01 | -8.8034E-01 | -1.6604E-01 | 9.6387E+00 | 2.3339E+01 |
| 7 | -2.4052 | -2.9807E-01 | 2.0817E-01 | -2.7093E-01 | 1.3623E-01 | 1.2179E-02 | -3.6405E-02 | 7.4516E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
