# Wide-angle lens, 3 elements, 0.51 mm, f/4.6

- lens: US8437091B2/example-7
- source: US8437091B2
- example: Example 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.51
- f_number: 4.6
- half_field_deg: 70.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.51 mm at f/4.6, with a
half field of 70.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 4.6 (focal length divided by entrance pupil diameter).
- Half field: 70.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.902910 | 0.3 | 1.592 / 60.6 | element 1, asphere |
| 2 | 0.176410 | 0.252 | air | asphere |
| 3 | 0.360100 | 0.353 | 1.634 / 23.8 | element 2, asphere |
| 4 | 2.369680 | 0.036 | air | asphere |
| 5 | infinity | 0.15 | air | stop |
| 6 | 1.343410 | 0.48 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.430010 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10.45206 | -7.0223E-01 | 7.7159E-01 | 1.13029E-01 | -3.81998E-01 |
| 2 | -2.28545 | 8.08617E+00 | -3.14909E+01 | -4.40284E+02 | 4.00765E+03 |
| 3 | -2.2588 | 5.17142E+00 | -4.68939E+01 | 6.54191E+02 | -3.4608E+03 |
| 4 | 20.8526 | 3.09484E-01 | 2.72861E+02 | -1.83352E+04 | 3.30927E+05 |
| 6 | -0.9700866 | -6.14536E-01 | -1.55264E+01 | 1.92275E+02 | -6.60085E+02 |
| 7 | -1 | -4.76195E+00 | 3.96035E+01 | -1.99969E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.51 | mm | 0.00512 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
