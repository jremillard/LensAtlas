# Miniature camera lens, 5 elements, 7.2 mm, f/2.4

- lens: US11609407B2/example-5
- source: US11609407B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 2.4
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.2 mm at f/2.4, with a half field of 16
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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7367 | air | stop |
| 2 | 1.6326 | 1.0974 | 1.544 / 56.44 | element 1, asphere |
| 3 | -48.6508 | 0.205 | air | asphere |
| 4 | 22.5536 | 0.2496 | 1.671 / 19.24 | element 2, asphere |
| 5 | 3.7549 | 0.5 | air | asphere |
| 6 | -4.3075 | 0.2979 | 1.614 / 25.59 | element 3, asphere |
| 7 | 42.8455 | 1.6213 | air | asphere |
| 8 | -2.241 | 0.25 | 1.544 / 56.44 | element 4, asphere |
| 9 | 165.3714 | 0.05 | air | asphere |
| 10 | 49.8108 | 0.8927 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.1347 | 0.2 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.17 |  |
| 13 | infinity | 0.5257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1404541 | -1.203901E-02 | 7.918856E-02 | -2.553516E-01 | 4.675312E-01 | -5.233542E-01 | 3.633341E-01 | -1.527004E-01 |
| 3 | 0 | 3.394558E-02 | 5.007861E-02 | -4.165866E-01 | 9.623321E-01 | -1.232269E+00 | 9.51413E-01 | -4.407782E-01 |
| 4 | 264.1489 | 7.371014E-02 | 4.707908E-01 | -3.471478E+00 | 1.069653E+01 | -1.936586E+01 | 2.159841E+01 | -1.456078E+01 |
| 5 | 1.564142 | -2.513409E-02 | 1.891094E+00 | -1.241728E+01 | 4.446775E+01 | -9.843845E+01 | 1.368194E+02 | -1.163017E+02 |
| 6 | -0.9950852 | 3.367861E-01 | -1.967334E+00 | 1.279863E+01 | -5.698635E+01 | 1.617984E+02 | -2.94246E+02 | 3.308428E+02 |
| 7 | 0 | 5.242605E-01 | -5.439702E+00 | 5.23342E+01 | -3.076243E+02 | 1.12426E+03 | -2.563585E+03 | 3.527459E+03 |
| 8 | 0 | 6.090194E-02 | -2.937105E-01 | 1.612716E-01 | 1.367569E+00 | -3.860242E+00 | 4.771726E+00 | -3.153347E+00 |
| 9 | 0 | 2.142377E-01 | -9.711624E-01 | 1.47736E+00 | -9.1522E-01 | -1.310929E-01 | 5.245585E-01 | -3.058168E-01 |
| 10 | 0 | 1.027797E-01 | -4.437229E-01 | 5.024013E-01 | -1.100272E-02 | -4.846704E-01 | 4.760663E-01 | -2.11672E-01 |
| 11 | 0 | -2.788012E-02 | -7.761265E-03 | 4.812177E-02 | -8.137479E-02 | 7.461064E-02 | -4.051055E-02 | 1.296352E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.550857E-02 | -3.517238E-03 |
| 3 | 1.131481E-01 | -1.240644E-02 |
| 4 | 5.450707E+00 | -8.716155E-01 |
| 5 | 5.536365E+01 | -1.133963E+01 |
| 6 | -2.084806E+02 | 5.585444E+01 |
| 7 | -2.660583E+03 | 8.355021E+02 |
| 8 | 1.0792E+00 | -1.495E-01 |
| 9 | 7.684529E-02 | -7.25E-03 |
| 10 | 4.635806E-02 | -4.044044E-03 |
| 11 | -2.197069E-03 | 1.553382E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.0 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
