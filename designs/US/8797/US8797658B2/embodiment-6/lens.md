# Miniature camera lens, 3 elements, 1.68 mm, f/2.5

- lens: US8797658B2/embodiment-6
- source: US8797658B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2.5
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 1.68 mm at f/2.5, with a half field of 34.2
degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.041 | air | stop |
| 2 | 0.856 | 0.352 | 1.566 / 61.1 | element 1, asphere |
| 3 | -8.753 | 0.209 | air | asphere |
| 4 | -0.831 | 0.415 | 1.64 / 23.3 | element 2, asphere |
| 5 | -1.589 | 0.176 | air | asphere |
| 6 | 0.606 | 0.325 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.561 | 0.3 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5208 | 1.8473E-02 | 1.4489E-01 | -6.674E+00 | -5.9077E+01 | 1.4674E+02 | 0 | 0 |
| 3 | -1 | -8.39E-01 | -2.7848E+00 | 1.5754E+01 | -2.5928E+02 | 7.9356E+02 | 0 | 0 |
| 4 | -1.5466 | -2.8422E-01 | -1.9506E+01 | 2.4488E+02 | -1.4351E+03 | 3.1828E+03 | 0 | 0 |
| 5 | -0.38894 | -1.7578E+00 | 1.0236E+01 | -2.8638E+01 | 8.1284E+01 | -1.2117E+02 | 8.32E+01 | 0 |
| 6 | -2.8171 | -2.4503E+00 | 5.7758E+00 | -8.0951E+00 | 6.5404E+00 | -2.2106E+00 | 0 | 0 |
| 7 | -2.4992 | -1.5239E+00 | 2.9926E+00 | -3.6138E+00 | 1.8648E+00 | 4.7511E-01 | -1.0586E+00 | 3.7098E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
