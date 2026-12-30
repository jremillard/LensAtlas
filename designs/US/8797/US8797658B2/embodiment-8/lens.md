# Miniature camera lens, 3 elements, 2.59 mm, f/2.5

- lens: US8797658B2/embodiment-8
- source: US8797658B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 2.5
- half_field_deg: 32.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.59 mm at f/2.5, with a half field of 32.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.642 | 0.376 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.74 | -0.034 | air | asphere |
| 3 | infinity | 0.46 | air | stop |
| 4 | -1.175 | 0.423 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.095 | 0.493 | air | asphere |
| 6 | 0.781 | 0.385 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.803 | 0.7 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.80543 | -2.1658E-01 | 6.0579E-01 | -6.0868E+00 | 1.5561E+01 | -1.9055E+01 | 0 |
| 2 | 15.547 | -2.7625E-01 | -5.9411E-01 | 2.1989E+00 | -8.0073E+00 | 8.9644E+00 | 0 |
| 4 | 0.01959 | -2.2458E-01 | 1.5482E+00 | -1.7047E+00 | 3.389E+00 | -1.1143E+01 | 1.5263E+01 |
| 5 | -0.93933 | -3.4954E-01 | 1.2794E+00 | -9.9347E-01 | 6.6786E-01 | -1.941E-01 | -1.2358E-01 |
| 6 | -2.391 | -2.6365E-01 | 1.8296E-01 | -6.9434E-02 | 1.1689E-02 | 1.7964E-04 | -2.3055E-04 |
| 7 | -1.8965 | -3.051E-01 | 1.9734E-01 | -7.6169E-02 | 1.4147E-02 | -7.3411E-04 | -9.3955E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
