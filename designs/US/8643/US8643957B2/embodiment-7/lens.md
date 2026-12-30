# Miniature camera lens, 6 elements, 3.13 mm, f/2.4

- lens: US8643957B2/embodiment-7
- source: US8643957B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.4
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.13 mm at f/2.4, with a half field of 41.1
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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.086 | air | stop |
| 2 | 1.831 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.732 | 0.145 | air | asphere |
| 4 | 2.642 | 0.232 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.76 | 0.132 | air | asphere |
| 6 | 2.434 | 0.468 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.297 | 0.354 | air | asphere |
| 8 | -0.811 | 0.232 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.271 | 0.05 | air | asphere |
| 10 | -36.324 | 0.631 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.774 | 0.103 | air | asphere |
| 12 | 2.886 | 0.335 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.641 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.8265 | 8.6803E-03 | 3.4519E-01 | -1.318E+00 | 1.1984E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | -4.0482 | -7.5541E-02 | -1.3257E-01 | 4.3824E-01 | -1.2998E+00 | 6.6948E-01 | -3.4242E-01 |
| 4 | -16.088 | -2.1967E-01 | 4.7331E-01 | -1.1747E+00 | 1.1553E+00 | 1.431E-02 | -1.9141E+00 |
| 5 | -5.7897 | -2.5963E-01 | 3.8748E-01 | -3.2281E-01 | 1.0281E-01 | -2.7697E-01 | 1.1116E-01 |
| 6 | -1.6237 | -1.6535E-01 | -6.3021E-02 | 1.1788E-01 | -1.1359E-01 | -1.1044E-01 | 1.2591E-01 |
| 7 | -1 | 4.2732E-03 | -1.8577E-01 | 2.9815E-02 | 5.0406E-03 | 2.8787E-02 | 2.7177E-03 |
| 8 | -1.5693 | 3.7123E-01 | -8.5438E-01 | 1.143E+00 | -9.2415E-01 | 5.9624E-01 | -2.0661E-01 |
| 9 | -2.3513 | 1.2315E-01 | -2.749E-01 | 3.3235E-01 | -2.4204E-01 | 1.3039E-01 | -3.1864E-02 |
| 10 | -20 | -1.3859E-01 | 1.7149E-01 | -9.8879E-02 | 1.4634E-02 | 1.5814E-03 | -2.8098E-04 |
| 11 | -4.7773 | -5.6386E-02 | 3.7777E-03 | 1.0819E-01 | -8.5354E-02 | 2.5726E-02 | -2.9866E-03 |
| 12 | -4.7432 | -1.23E-01 | 3.405E-02 | -6.324E-03 | 4.5304E-04 | 1.9031E-04 | -4.044E-05 |
| 13 | -4.9064 | -7.5427E-02 | 2.2913E-02 | -6.2205E-03 | 1.0703E-03 | -1.2687E-04 | 7.6515E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
