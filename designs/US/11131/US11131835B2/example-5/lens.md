# Miniature camera lens, 5 elements, 3.93 mm, f/2

- lens: US11131835B2/example-5
- source: US11131835B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.93 mm at f/2, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4053 | air | stop |
| 2 | 1.3304 | 0.6315 | 1.544 / 55.86 | element 1, asphere |
| 3 | 4.6353 | 0.0854 | air | asphere |
| 4 | 5.7178 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.7845 | 0.3812 | air | asphere |
| 6 | infinity | 0.2912 | 1.661 / 20.37 | element 3, asphere |
| 7 | infinity | 0.4429 | air | asphere |
| 8 | -9.6211 | 0.7331 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1825 | 0.1555 | air | asphere |
| 10 | -4.4413 | 0.5609 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.3938 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3269481 | -1.713211E-02 | 2.965612E-01 | -1.06995E+00 | 2.317118E+00 | -2.842019E+00 | 1.867537E+00 | -5.1E-01 | 0 | 0 |
| 3 | 0 | -1.089584E-01 | 2.53616E-01 | -5.498103E-01 | 1.029081E+00 | -1.20451E+00 | 7.29126E-01 | -1.971849E-01 | 0 | 0 |
| 4 | 2.775376 | -1.71185E-01 | 4.454429E-01 | -5.769788E-01 | 5.079442E-01 | -8.773472E-02 | -2.94266E-01 | 1.675457E-01 | 0 | 0 |
| 5 | -3.768602 | -5.887829E-02 | 5.246716E-01 | -1.449662E+00 | 4.130582E+00 | -7.250711E+00 | 6.912092E+00 | -2.561335E+00 | 0 | 0 |
| 6 | 0 | -1.330637E-01 | -5.244185E-01 | 3.353441E+00 | -1.434036E+01 | 4.053885E+01 | -7.442541E+01 | 8.463494E+01 | -5.356232E+01 | 1.41E+01 |
| 7 | 0 | -1.615827E-01 | 2.623292E-01 | -1.781878E+00 | 6.705794E+00 | -1.465825E+01 | 1.965618E+01 | -1.557793E+01 | 6.633183E+00 | -1.167457E+00 |
| 8 | 0 | -2.062556E-03 | -1.341591E-01 | 2.601071E-01 | -3.383965E-01 | 3.298012E-01 | -2.015202E-01 | 7.071495E-02 | -1.305443E-02 | 9.847315E-04 |
| 9 | -6.054045 | -1.601204E-01 | 2.480958E-01 | -3.251245E-01 | 3.489917E-01 | -2.338378E-01 | 9.321847E-02 | -2.168448E-02 | 2.723428E-03 | -1.427979E-04 |
| 10 | -0.7590018 | -1.621482E-01 | 1.061741E-01 | -1.507094E-02 | -2.479968E-03 | -1.455415E-03 | 1.517585E-03 | -4.213211E-04 | 5.121268E-05 | -2.373881E-06 |
| 11 | -9.49281 | -1.305058E-01 | 9.124288E-02 | -4.87232E-02 | 1.859601E-02 | -5.018168E-03 | 9.274263E-04 | -1.114817E-04 | 7.848109E-06 | -2.443819E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 5.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
