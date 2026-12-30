# Miniature camera lens, 6 elements, 3.95 mm, f/2.8

- lens: US8310767B2/example-6
- source: US8310767B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.95 mm at f/2.8, with a
half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.536200 | 0.515 | 1.544 / 55.9 | element 1, asphere |
| 2 | -13.362900 | -0.001 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | -8.389300 | 0.25 | 1.633 / 23.4 | element 2, asphere |
| 5 | 8.440300 | 0.51 | air | asphere |
| 6 | -3.524800 | 0.258 | 1.634 / 23.8 | element 3, asphere |
| 7 | -7.154700 | 0.132 | air | asphere |
| 8 | -3.061300 | 0.494 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.997680 | 0.178 | air | asphere |
| 10 | -1.677850 | 0.557 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.754040 | 0.05 | air | asphere |
| 12 | 10.526300 | 0.498 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.822090 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.76733 | 2.25349E-01 | -2.1347E-01 | 1.83909E-01 | -1.4702E-01 | 2.93978E-02 | -2.07518E-02 |
| 2 | 25.0516 | -2.16164E-02 | 1.97099E-02 | -1.41822E-01 | 3.80872E-01 | -5.65306E-01 | 3.20589E-01 |
| 4 | 47.9246 | 1.16518E-02 | 8.70036E-03 | 3.23981E-01 | -9.95299E-01 | 1.42245E+00 | -6.99006E-01 |
| 5 | -100 | -4.84819E-03 | -3.5783E-02 | 1.83209E-01 | -5.3942E-01 | 4.58355E-01 | -1.14126E-01 |
| 6 | -1 | -3.18795E-01 | -2.06893E-01 | 3.63879E-01 | -6.25335E-01 | 3.49471E-01 | 0 |
| 7 | -11.0335 | -1.74282E-01 | -4.25481E-02 | 1.1836E-01 | -6.96751E-02 | 5.46121E-02 | 0 |
| 8 | 4.58466 | 5.49511E-02 | 6.45882E-02 | -2.11647E-01 | 2.93254E-01 | -1.78246E-01 | 4.17346E-02 |
| 9 | -0.00218333 | -1.95873E-02 | 1.51708E-02 | 3.95151E-03 | 2.37644E-03 | 0 | 0 |
| 10 | 0.2371 | 2.42258E-02 | 1.9435E-03 | 4.99062E-03 | 4.42265E-03 | 0 | 0 |
| 11 | -3.91262 | -1.31643E-01 | 1.57331E-01 | -1.38987E-01 | 6.88661E-02 | -1.45365E-02 | 8.38551E-04 |
| 12 | -1.00001 | -4.04985E-02 | -2.6568E-02 | 1.22995E-02 | -9.84105E-04 | -1.5606E-04 | 2.01264E-05 |
| 13 | -6.57332 | -6.30975E-02 | 1.94809E-02 | -7.1536E-03 | 1.65201E-03 | -2.20339E-04 | 1.27548E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
