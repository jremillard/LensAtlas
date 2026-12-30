# Miniature camera lens, 6 elements, 3.33 mm, f/2.08

- lens: US8830594B1/embodiment-11
- source: US8830594B1
- example: Embodiment 11, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.08
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.33 mm at f/2.08, with a half field of
40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.871 | 0.448 | 1.535 / 56.3 | element 1, asphere |
| 3 | 5.418 | 0.213 | air | asphere |
| 4 | 2.677 | 0.245 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.982 | 0.235 | air | asphere |
| 6 | -64.388 | 0.55 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.516 | 0.229 | air | asphere |
| 8 | -0.73 | 0.394 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.504 | 0.057 | air | asphere |
| 10 | 2.21 | 0.409 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.257 | 0.071 | air | asphere |
| 12 | 1.198 | 0.566 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.052 | 0.8 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.95391 | -1.0613E-02 | -8.3456E-02 | 4.1238E-01 | -1.2333E+00 | 1.6831E+00 | -9.606E-01 | 0 |
| 3 | 10 | -1.0318E-01 | 9.5682E-03 | -5.1426E-02 | -1.9554E-01 | 2.9784E-01 | -2.8253E-01 | 0 |
| 4 | -1.7234 | -2.1422E-01 | -4.3294E-01 | 1.576E+00 | -3.6642E+00 | 4.1735E+00 | -2.1217E+00 | 0 |
| 5 | -5.1323 | -7.6902E-02 | -2.1791E-01 | 4.3632E-01 | -5.2062E-01 | 3.067E-01 | -1.109E-01 | 0 |
| 6 | -50 | -5.2376E-02 | 1.3397E-01 | -5.4119E-01 | 7.3861E-01 | -5.5305E-01 | 1.6841E-01 | 0 |
| 7 | -2.8063 | -1.2925E-01 | 5.3618E-02 | 5.229E-02 | -1.8959E-01 | 1.0953E-01 | -1.6108E-03 | 0 |
| 8 | -1.6325 | 1.4911E-01 | -1.9551E-01 | 4.3287E-01 | -4.5119E-01 | 2.6005E-01 | -7.0026E-02 | 0 |
| 9 | -1.1537 | -6.0414E-02 | 1.3872E-01 | -1.1935E-01 | 1.1037E-01 | -5.022E-02 | 7.9383E-03 | 0 |
| 10 | -6.4469 | 8.0293E-02 | -1.3758E-01 | 6.1659E-02 | -1.2164E-02 | -1.8323E-03 | 1.5013E-03 | -2.1127E-04 |
| 11 | -9.5202 | 1.8226E-01 | -2.2839E-01 | 1.1753E-01 | -3.6051E-02 | 6.5466E-03 | -5.9415E-04 | 1.7024E-05 |
| 12 | -4.0531 | -1.8829E-01 | 6.7981E-02 | -1.0849E-02 | 8.459E-04 | -3.6197E-05 | 2.7309E-06 | -1.9451E-07 |
| 13 | -3.4238 | -1.3061E-01 | 5.505E-02 | -1.4859E-02 | 2.4766E-03 | -2.5796E-04 | 1.5388E-05 | -4.0562E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
