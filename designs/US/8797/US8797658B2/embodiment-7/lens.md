# Miniature camera lens, 3 elements, 2.06 mm, f/2.5

- lens: US8797658B2/embodiment-7
- source: US8797658B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.5
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.06 mm at f/2.5, with a half field of 28.6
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
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.086 | air | stop |
| 2 | 0.786 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | -33.495 | 0.231 | air | asphere |
| 4 | -0.876 | 0.498 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.393 | 0.17 | air | asphere |
| 6 | 0.745 | 0.419 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.76 | 0.35 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.131 | 1.1183E-01 | 3.7176E-01 | -2.4639E+00 | 1.0791E+01 | -1.5386E+02 | 0 | 0 |
| 3 | -90 | -4.9794E-01 | -2.9598E+00 | 2.3642E+01 | -2.2736E+02 | 4.9585E+02 | 0 | 0 |
| 4 | -1.4852 | -3.0065E-01 | -1.9061E+01 | 2.6307E+02 | -1.6686E+03 | 3.5802E+03 | 0 | 0 |
| 5 | 0.53895 | -1.7663E+00 | 9.9039E+00 | -2.859E+01 | 7.5109E+01 | -1.2854E+02 | 1.0341E+02 | 0 |
| 6 | -3.3224 | -2.3157E+00 | 5.6956E+00 | -8.1336E+00 | 6.598E+00 | -2.2543E+00 | 0 | 0 |
| 7 | -1.5308 | -1.6323E+00 | 2.8719E+00 | -3.3637E+00 | 1.7801E+00 | 4.5016E-01 | -1.0778E+00 | 3.8643E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
