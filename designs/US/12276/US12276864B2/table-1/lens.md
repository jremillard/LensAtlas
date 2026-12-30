# Miniature camera lens, 6 elements, 7.1 mm, f/1.99

- lens: US12276864B2/table-1
- source: US12276864B2
- example: Table 1a, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1
- f_number: 1.99
- half_field_deg: 15.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.1 mm
at f/1.99, with a half field of 15.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.887 behind surface 1, as printed in the patent.
- F-number 1.99 (focal length divided by entrance pupil diameter).
- Half field: 15.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.036 | 1.515 | 1.54 / 56.14 | element 1, asphere |
| 2 | -6.994 | 0.03 | air | asphere |
| 3 | -37.965 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 5.175 | 0.111 | air | asphere |
| 5 | 2.595 | 0.253 | 1.64 / 23.54 | element 3, asphere |
| 6 | 2.063 | 1.141 | air | asphere |
| 7 | -7.941 | 0.264 | 1.54 / 56.14 | element 4, asphere |
| 8 | 5.542 | 0.563 | air | asphere |
| 9 | -120.696 | 0.515 | 1.64 / 23.54 | element 5, asphere |
| 10 | -9.959 | 0.329 | air | asphere |
| 11 | -4.043 | 0.608 | 1.54 / 56.14 | element 6, asphere |
| 12 | -7.371 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.859 | 2.464E-02 | -1.01E-03 | 3.63E-03 | -6.08E-03 | 6.18E-03 | -3.71E-03 | 1.3E-03 | -2.5E-04 | 2E-05 |
| 2 | -8.027 | -8.826E-02 | 2.148E-01 | -2.801E-01 | 2.269E-01 | -1.149E-01 | 3.507E-02 | -5.81E-03 | 3.7E-04 | 1E-05 |
| 3 | 5.517 | -6.757E-02 | 9.076E-02 | 6.592E-02 | -3.721E-01 | 5.231E-01 | -3.782E-01 | 1.538E-01 | -3.357E-02 | 3.07E-03 |
| 4 | 5.517 | -3.73E-02 | -9.889E-02 | 6.615E-01 | -1.447E+00 | 1.637E+00 | -1.002E+00 | 3.132E-01 | -3.592E-02 | -1.63E-03 |
| 5 | -14.48 | -8.554E-02 | -6.161E-02 | 8.075E-01 | -1.909E+00 | 2.301E+00 | -1.521E+00 | 5.218E-01 | -6.944E-02 | -2.01E-03 |
| 6 | -13.13 | 2.34E-03 | -1.501E-01 | 6.954E-01 | -1.505E+00 | 1.873E+00 | -1.346E+00 | 5.121E-01 | -7.901E-02 | -7.7E-04 |
| 7 | 11.7 | -1.075E-01 | 1.75E-03 | 4.003E-01 | -1.158E+00 | 1.775E+00 | -1.783E+00 | 1.193E+00 | -5.198E-01 | 1.115E-01 |
| 8 | 0.8007 | -5.74E-02 | 3.228E-02 | 2.728E-01 | -6.009E-01 | 6.365E-01 | -3.433E-01 | 5.065E-02 | 2.677E-02 | -8.14E-03 |
| 9 | -13.64 | -2.531E-02 | -9.415E-02 | 5.94E-03 | 1.266E-01 | -1.027E-01 | -7.985E-02 | 1.66E-01 | -8.972E-02 | 1.639E-02 |
| 10 | 7.391 | 3.836E-02 | -1.226E-01 | -1.15E-01 | 3.164E-01 | -2.696E-01 | 1.021E-01 | -5.96E-03 | -6.68E-03 | 1.36E-03 |
| 11 | 1.307 | 6.371E-02 | -1.077E-02 | -2.905E-01 | 4.022E-01 | -2.457E-01 | 8.35E-02 | -1.647E-02 | 1.77E-03 | -8E-05 |
| 12 | 5.645 | -3.018E-02 | 3.297E-02 | -1.023E-01 | 9.862E-02 | -4.548E-02 | 1.113E-02 | -1.34E-03 | 4E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1 | mm | 0.213 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.105 mm and the rays meet; with the printed
  ones it is 7.255 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 9.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
