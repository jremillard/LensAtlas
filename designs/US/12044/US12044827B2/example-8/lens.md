# Miniature camera lens, 6 elements, 6.31 mm, f/2.15

- lens: US12044827B2/example-8
- source: US12044827B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.31
- f_number: 2.15
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.31 mm at f/2.15, with a
half field of 23.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6873 behind surface 1, as printed in the patent.
- F-number 2.15 (focal length divided by entrance pupil diameter).
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7870 | 1.0531 | 1.55 / 56.1 | element 1, asphere |
| 2 | -66.6667 | 0.0301 | air | asphere |
| 3 | 35.4319 | 0.33 | 1.68 / 19.2 | element 2, asphere |
| 4 | 73.9938 | 0.1332 | air | asphere |
| 5 | infinity | 0.0509 | air |  |
| 6 | -4.3650 | 0.279 | 1.55 / 56.1 | element 3, asphere |
| 7 | 33.0431 | 0.3681 | air | asphere |
| 8 | 14.1110 | 0.279 | 1.68 / 19.2 | element 4, asphere |
| 9 | 5.1137 | 0.9232 | air | asphere |
| 10 | 15.0485 | 0.279 | 1.55 / 56.1 | element 5, asphere |
| 11 | 3.6347 | 0.4434 | air | asphere |
| 12 | 17.7927 | 0.6275 | 1.68 / 19.2 | element 6, asphere |
| 13 | 13.8913 | 0.2715 | air | asphere |
| 14 | infinity | 0.21 | air | conic |
| 15 | infinity | 0.5017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.2011 | 6.9616E-02 | -4.7527E-02 | 1.1776E-01 | -2.1233E-01 | 2.4402E-01 | -1.7511E-01 | 7.606E-02 | -1.8301E-02 | 1.8654E-03 |
| 2 | -99 | -4.1451E-01 | 1.6098E+00 | -3.4885E+00 | 5.0071E+00 | -4.8738E+00 | 3.1695E+00 | -1.312E+00 | 3.1065E-01 | -3.182E-02 |
| 3 | 44.6745 | -4.1652E-01 | 1.5846E+00 | -3.478E+00 | 5.0019E+00 | -4.8728E+00 | 3.192E+00 | -1.3417E+00 | 3.2498E-01 | -3.4265E-02 |
| 4 | 50 | 1.0147E-02 | 3.4711E-01 | -1.1913E+00 | 1.9378E+00 | -1.9083E+00 | 1.2466E+00 | -5.4318E-01 | 1.4337E-01 | -1.7152E-02 |
| 6 | -97.4772 | 3.4949E-01 | -2.8231E-01 | -4.0676E-01 | 1.6344E+00 | -2.5877E+00 | 2.6783E+00 | -1.8294E+00 | 7.3166E-01 | -1.2792E-01 |
| 7 | -99 | 3.7345E-01 | -5.9242E-01 | 6.4086E-02 | 2.2775E+00 | -6.5783E+00 | 1.0343E+01 | -9.6829E+00 | 5.0425E+00 | -1.1276E+00 |
| 8 | -99 | -4.9246E-02 | -3.9916E-01 | 1.163E+00 | -3.1019E+00 | 5.9355E+00 | -7.1203E+00 | 5.0641E+00 | -1.9165E+00 | 2.7677E-01 |
| 9 | 19.4485 | -4.7571E-02 | -2.1259E-01 | 7.5575E-01 | -2.0767E+00 | 4.2796E+00 | -5.6061E+00 | 4.431E+00 | -1.9227E+00 | 3.4814E-01 |
| 10 | -16.6663 | -9.8254E-02 | 4.2103E-02 | -6.5044E-02 | -2.0367E-02 | 1.2091E-01 | -1.2384E-01 | 6.2073E-02 | -1.553E-02 | 1.538E-03 |
| 11 | -2.9279 | -1.1389E-01 | 1.2496E-01 | -1.8383E-01 | 1.5918E-01 | -8.5177E-02 | 2.7547E-02 | -4.8004E-03 | 2.9629E-04 | 1.2332E-05 |
| 12 | 31.2863 | -9.6367E-02 | 7.6964E-02 | -4.4469E-02 | 1.8253E-02 | -5.9595E-03 | 1.7486E-03 | -3.9288E-04 | 5.1945E-05 | -2.9065E-06 |
| 13 | -99 | -9.598E-02 | 4.9461E-02 | -2.769E-02 | 1.2619E-02 | -4.0244E-03 | 8.3915E-04 | -9.7609E-05 | 4.3862E-06 | 3.9502E-08 |
| 14 | 64.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.31 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2
  the focal length is 6.309 mm and the rays meet; with the printed ones it is 6.21 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 8.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
