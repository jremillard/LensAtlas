# Miniature camera lens, 3 elements, 2.93 mm, f/2.5

- lens: US8797658B2/embodiment-1
- source: US8797658B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.5
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.93 mm at f/2.5, with a half field of 30.3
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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.286 | 0.493 | 1.544 / 55.9 | element 1, asphere |
| 2 | 100 | 0.011 | air | asphere |
| 3 | infinity | 0.458 | air | stop |
| 4 | -1.147 | 0.606 | 1.607 / 26.6 | element 2, asphere |
| 5 | -2.449 | 0.342 | air | asphere |
| 6 | 0.963 | 0.459 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.083 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.15944 | -5.2788E-02 | 8.4006E-03 | -4.5196E-01 | 5.6291E-01 | -1.1091E+00 | 0 |
| 2 | 0 | -1.0051E-01 | -4.1312E-01 | 1.606E+00 | -6.6678E+00 | 8.7427E+00 | 0 |
| 4 | 0.35249 | -1.2622E-01 | 5.7672E-01 | -1.1376E+00 | 4.069E+00 | -1.3669E+01 | 1.5263E+01 |
| 5 | 1.9623 | -3.7487E-01 | 1.0474E+00 | -9.7938E-01 | 4.2627E-01 | 3.653E-01 | -3.4007E-01 |
| 6 | -4.0891 | -2.3101E-01 | 1.6527E-01 | -6.4175E-02 | 9.487E-03 | 1.2034E-03 | -4.6992E-04 |
| 7 | -2.2901 | -2.907E-01 | 1.8767E-01 | -8.2304E-02 | 1.7383E-02 | -7.0247E-04 | -2.982E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
