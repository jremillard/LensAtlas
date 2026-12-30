# Miniature camera lens, 5 elements, 3.94 mm, f/1.8

- lens: US11131835B2/example-3
- source: US11131835B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 1.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.94 mm at f/1.8, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4641 | air | stop |
| 2 | 1.3958 | 0.69 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.3821 | 0.1204 | air | asphere |
| 4 | 13.2526 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 3.4045 | 0.2908 | air | asphere |
| 6 | 8.7789 | 0.31 | 1.661 / 20.37 | element 3, asphere |
| 7 | 15.3198 | 0.548 | air | asphere |
| 8 | -7.2178 | 0.6337 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.0795 | 0.1527 | air | asphere |
| 10 | -5.0543 | 0.4559 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.2831 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.6388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4736398 | 3.139409E-03 | 1.185715E-01 | -3.669964E-01 | 7.294864E-01 | -8.387147E-01 | 5.23412E-01 | -1.396E-01 | 0 | 0 |
| 3 | 0 | -1.520894E-01 | 4.763667E-01 | -1.319504E+00 | 2.495123E+00 | -2.772797E+00 | 1.597178E+00 | -3.745647E-01 | 0 | 0 |
| 4 | 4.490399 | -2.479466E-01 | 9.185524E-01 | -2.076525E+00 | 3.7079E+00 | -4.255825E+00 | 2.654877E+00 | -6.769271E-01 | 0 | 0 |
| 5 | -7.594533 | -1.009827E-01 | 3.291764E-01 | 5.606815E-01 | -3.023702E+00 | 5.886168E+00 | -5.57138E+00 | 2.193319E+00 | 0 | 0 |
| 6 | 0 | -1.99864E-01 | -4.510297E-02 | -8.087428E-02 | 2.498081E+00 | -1.339239E+01 | 3.535904E+01 | -5.121699E+01 | 3.894939E+01 | -1.225001E+01 |
| 7 | 0 | -1.619674E-01 | 1.62379E-01 | -9.950482E-01 | 3.295423E+00 | -6.567917E+00 | 8.168819E+00 | -6.225716E+00 | 2.695539E+00 | -5.098844E-01 |
| 8 | 0 | 3.129797E-03 | -4.090294E-02 | -1.392205E-01 | 3.944472E-01 | -5.001498E-01 | 3.520806E-01 | -1.381154E-01 | 2.829786E-02 | -2.370447E-03 |
| 9 | -3.974508 | -1.199651E-02 | -8.588449E-02 | 8.571423E-02 | -2.278392E-02 | -3.252351E-03 | 3.755366E-03 | -1.411662E-03 | 3.249048E-04 | -3.288952E-05 |
| 10 | -0.8379126 | -1.277279E-01 | -7.635982E-03 | 9.509768E-02 | -6.191041E-02 | 1.876813E-02 | -2.857193E-03 | 1.523405E-04 | 1.06294E-05 | -1.234773E-06 |
| 11 | -8.658319 | -1.308176E-01 | 8.319776E-02 | -4.158989E-02 | 1.489375E-02 | -3.758137E-03 | 6.468312E-04 | -7.286912E-05 | 4.951601E-06 | -1.562603E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
