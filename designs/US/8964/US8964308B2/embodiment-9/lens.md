# Miniature camera lens, 5 elements, 3.21 mm, f/2.9

- lens: US8964308B2/embodiment-9
- source: US8964308B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.9
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.21 mm at f/2.9, with a
half field of 34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.308 | 0.526 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.174 | 0.03 | air | asphere |
| 3 | infinity | 0.073 | air | stop |
| 4 | -10.052 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.688 | 0.367 | air | asphere |
| 6 | 1.476 | 0.29 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.345 | 0.291 | air | asphere |
| 8 | -1.961 | 0.424 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.197 | 0.163 | air | asphere |
| 10 | 2.44 | 0.816 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.279 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.6243 | -7.5639E-02 | 1.7537E-01 | -1.5946E+00 | 3.6539E+00 | -3.9953E+00 | 1.6567E+00 |
| 2 | -11.886 | -1.344E-01 | 8.7712E-02 | 1.7245E-01 | -1.3908E+00 | 2.181E+00 | -1.1136E+00 |
| 4 | -86.51 | 6.5045E-02 | 7.2244E-01 | -1.554E+00 | 1.3403E+00 | 7.2879E-01 | -7.6651E-01 |
| 5 | -10.789 | -1.2309E-01 | 8.7082E-01 | -1.7245E+00 | 9.4994E-01 | 1.7509E+00 | -1.2268E+00 |
| 6 | -2.6676 | -2.2088E-01 | 3.2256E-01 | -1.699E+00 | 4.561E+00 | -7.1822E+00 | 4.192E+00 |
| 7 | 1 | -1.2312E-01 | -4.4933E-01 | 1.0195E+00 | -1.6176E+00 | 1.1548E+00 | -2.2875E-01 |
| 8 | -8.4436 | -2.0883E-02 | -4.8785E-01 | 5.1298E-01 | 9.6554E-01 | -1.467E+00 | 5.1529E-01 |
| 9 | 0.17005 | -4.2336E-01 | 6.5106E-01 | -9.5543E-01 | 1.3735E+00 | -9.156E-01 | 2.0271E-01 |
| 10 | -31.566 | -5.7603E-01 | 2.5913E-01 | 7.6184E-02 | -1.3303E-01 | 1.7012E-02 | -1.9352E-02 |
| 11 | -4.2876 | -2.3991E-01 | 1.7397E-01 | -9.3625E-02 | 3.1727E-02 | -6.5171E-03 | 5.9345E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.55 | mm | 0.0524 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -91.45 | mm | 0.732 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
