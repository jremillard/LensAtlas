# Miniature camera lens, 7 elements, 3.66 mm, f/1.799

- lens: US10509205B2/table-1
- source: US10509205B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 1.799
- half_field_deg: 37.965
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 13 aspheric surfaces. The focal length is 3.66 mm at f/1.799, with a half field of
37.965 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 1, as printed in the patent.
- F-number 1.799 (focal length divided by entrance pupil diameter).
- Half field: 37.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.862 | 0.499 | 1.5440 / 56.10 | element 1, asphere |
| 2 | 14.476 | 0.045 | air | asphere |
| 3 | 1.682 | 0.209 | 1.9100 / 21.40 | element 2, asphere |
| 4 | 1.297 | 0.434 | air | asphere |
| 5 | 104.874 | 0.592 | 1.5440 / 56.10 | element 3, asphere |
| 6 | -6.657 | 0.006 | air | asphere |
| 7 | -9.354 | 0.23 | 1.6400 / 22.40 | element 4, asphere |
| 8 | -11.849 | 0.125 | air | asphere |
| 9 | -104.942 | 0.2 | 1.6400 / 22.40 | element 5, asphere |
| 10 | -601.005 | 0.268 | air |  |
| 11 | 1.910 | 0.413 | 1.5440 / 56.10 | element 6, asphere |
| 12 | 7.806 | 0.62 | air | asphere |
| 13 | -7.636587 | 0.25 | 1.5350 / 56.10 | element 7, asphere |
| 14 | 1.863599 | 0.175 | air | asphere |
| 15 | infinity | 0.21 | 1.5160 / 64.16 | filter or cover glass |
| 16 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.82564 | 2.3727E-02 | -4.1634E-02 | 7.4964E-02 | -9.7621E-02 | 6.2981E-02 | -1.2243E-02 | -5.8284E-03 |
| 2 | 43.758 | -2.3762E-01 | 8.6267E-01 | -2.0073E+00 | 3.0021E+00 | -2.7846E+00 | 1.4384E+00 | -3.1843E-01 |
| 3 | -1.4334 | -2.6042E-01 | 6.7235E-01 | -1.3192E+00 | 1.9357E+00 | -1.8464E+00 | 9.8423E-01 | -2.2385E-01 |
| 4 | -0.19295 | -1.811E-01 | 1.7694E-01 | -3.3004E-02 | -1.9672E-01 | 3.8248E-01 | -3.5077E-01 | 1.2369E-01 |
| 5 | 131.4 | -5.831E-02 | 2.1426E-01 | -9.7899E-01 | 2.2591E+00 | -3.0411E+00 | 2.2281E+00 | -6.9559E-01 |
| 6 | 35.111 | -1.2903E+00 | 6.9505E+00 | -2.0892E+01 | 3.4571E+01 | -3.2029E+01 | 1.5576E+01 | -3.1012E+00 |
| 7 | 27.097 | -1.1679E+00 | 5.7705E+00 | -1.7386E+01 | 2.8791E+01 | -2.6447E+01 | 1.2616E+01 | -2.435E+00 |
| 8 | 70.176 | 9.3695E-02 | -7.5355E-01 | 9.4546E-01 | -5.303E-01 | 8.7611E-02 | 2.6628E-02 | -7.8991E-03 |
| 9 | 27.106 | 3.3319E-01 | -7.6245E-01 | 8.0822E-01 | -4.896E-01 | 1.6561E-01 | -2.7437E-02 | 1.4993E-03 |
| 11 | -2.3192 | -9.3375E-02 | -1.1702E-01 | 1.1582E-01 | -7.7978E-03 | -3.882E-02 | 1.8201E-02 | -2.6177E-03 |
| 12 | -89.361 | 1.3331E-01 | -3.4814E-01 | 2.9388E-01 | -1.2525E-01 | 2.4292E-02 | -1.0155E-03 | -1.615E-04 |
| 13 | 14.452 | -2.9043E-01 | 8.0955E-02 | 2.5085E-02 | -1.7309E-02 | 3.5765E-03 | -2.7153E-04 | 2.0801E-06 |
| 14 | -7.408 | -2.1381E-01 | 1.1645E-01 | -3.988E-02 | 8.5547E-03 | -1.1079E-03 | 7.5354E-05 | -2.031E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.965 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
