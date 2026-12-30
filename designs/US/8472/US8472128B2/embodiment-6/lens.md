# Miniature camera lens, 6 elements, 3.32 mm, f/2.8

- lens: US8472128B2/embodiment-6
- source: US8472128B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.8
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.32 mm at f/2.8, with a
half field of 33.2 degrees.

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
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4087 | 0.764 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.83118 | -0.074 | air | asphere |
| 3 | infinity | 0.163 | air | stop |
| 4 | 4.9665 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.9591 | 0.1 | air | asphere |
| 6 | 2.0639 | 0.306 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.36233 | 0.437 | air | asphere |
| 8 | -48.6398 | 0.271 | 1.65 / 21.4 | element 4, asphere |
| 9 | 12.7788 | 0.203 | air | asphere |
| 10 | -4.0978 | 0.646 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.78523 | 0.117 | air | asphere |
| 12 | -43.1055 | 0.486 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.84335 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20 | -6.02304E-02 | -1.01947E-01 | 2.11077E-01 | -3.23391E-01 | 1.85885E-01 | -2.53315E-02 |
| 2 | -9.35072 | -8.86542E-02 | -1.16243E-01 | 1.97227E-01 | -7.53916E-02 | -8.08674E-02 | 9.99021E-03 |
| 4 | -20 | 7.09871E-02 | -2.97448E-01 | 5.19817E-01 | -7.69377E-01 | 8.27201E-01 | -3.883E-01 |
| 5 | -3.62741 | -4.7194E-02 | -5.67199E-02 | -1.19014E-01 | 1.4832E-01 | -3.56196E-08 | 0 |
| 6 | -2.44943 | 1.04494E-02 | 2.37164E-02 | -7.95636E-02 | 1.16708E-01 | -3.79679E-08 | 0 |
| 7 | -7.03668 | -1.66084E-02 | 7.53568E-03 | 8.24025E-02 | -2.80714E-01 | 3.71524E-01 | -1.46766E-01 |
| 8 | -1 | -2.68206E-01 | -1.71626E-01 | 3.66557E-01 | -3.73879E-01 | 1.69579E-01 | -7.7134E-05 |
| 9 | -1 | -2.08582E-01 | -7.86278E-02 | 1.46042E-01 | -5.62338E-02 | 4.44843E-02 | -1.62374E-02 |
| 10 | 10.7102 | 5.03493E-02 | 5.84413E-02 | -2.14858E-01 | 2.98697E-01 | -1.74881E-01 | 3.8077E-02 |
| 11 | -3.81664 | -1.08684E-01 | 1.73512E-01 | -1.24636E-01 | 6.51349E-02 | -1.74623E-02 | 7.79536E-04 |
| 12 | -1 | -5.99344E-02 | -4.74963E-02 | 4.20968E-02 | -7.10379E-03 | -2.249E-03 | 6.26314E-04 |
| 13 | -6.29453 | -8.93447E-02 | 3.4098E-02 | -1.2523E-02 | 2.98857E-03 | -4.50979E-04 | 2.55932E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
