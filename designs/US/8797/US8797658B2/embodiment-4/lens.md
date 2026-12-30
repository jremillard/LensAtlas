# Miniature camera lens, 3 elements, 2.74 mm, f/2.5

- lens: US8797658B2/embodiment-4
- source: US8797658B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.5
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.74 mm at f/2.5, with a half field of 31.9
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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.963 | 0.524 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.181 | -0.08 | air | asphere |
| 3 | infinity | 0.43 | air | stop |
| 4 | -1.174 | 0.734 | 1.607 / 26.6 | element 2, asphere |
| 5 | -5.858 | 0.32 | air | asphere |
| 6 | 0.834 | 0.524 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.975 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6412 | -1.9489E-01 | 7.8253E-01 | -6.6972E+00 | 1.727E+01 | -1.9055E+01 | 0 |
| 2 | 3.6135 | -1.6664E-01 | -6.7346E-01 | 3.0892E+00 | -8.8087E+00 | 8.9644E+00 | 0 |
| 4 | -0.80429 | -5.1937E-02 | 5.6069E-01 | -1.1462E+00 | 3.6535E+00 | -1.1143E+01 | 1.5263E+01 |
| 5 | 15.144 | -3.9382E-01 | 1.1392E+00 | -1.0642E+00 | 6.1384E-01 | -3.7815E-01 | 2.3648E-01 |
| 6 | -3.3236 | -2.1523E-01 | 1.8397E-01 | -7.4942E-02 | 1.112E-02 | 9.0852E-04 | -3.4382E-04 |
| 7 | -1.7129 | -3.1534E-01 | 2.0775E-01 | -7.7168E-02 | 1.3616E-02 | -8.1778E-04 | -6.4318E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
