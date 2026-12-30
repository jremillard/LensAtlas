# Miniature camera lens, 5 elements, 7.48 mm, f/2.4

- lens: US11500177B2/example-1
- source: US11500177B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.4
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.48 mm at f/2.4, with a half field of 15.1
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
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.715 | air | stop |
| 2 | 1.8040 | 1.0854 | 1.544 / 56.44 | element 1, asphere |
| 3 | -37.1767 | 0.2102 | air | asphere |
| 4 | 11.2930 | 0.25 | 1.671 / 19.24 | element 2, asphere |
| 5 | 3.7779 | 0.551 | air | asphere |
| 6 | -4.1268 | 0.2501 | 1.614 / 25.59 | element 3, asphere |
| 7 | 93.0084 | 1.9982 | air | asphere |
| 8 | -3.8734 | 0.35 | 1.535 / 55.69 | element 4, asphere |
| 9 | 11.2600 | 0.0629 | air | asphere |
| 10 | 165.6903 | 0.8002 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.8170 | 0.63 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.17 | filter or cover glass |
| 13 | infinity | 0.1015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1944167 | -2.523871E-02 | 9.199157E-02 | -1.789006E-01 | 2.12089E-01 | -1.587167E-01 | 7.473722E-02 | -2.125279E-02 | 3.24386E-03 | -1.936626E-04 |
| 3 | 0.004529002 | -5.277475E-02 | 4.436954E-01 | -1.274724E+00 | 2.060547E+00 | -2.076866E+00 | 1.32633E+00 | -5.214595E-01 | 1.15156E-01 | -1.092755E-02 |
| 4 | -0.006569297 | -1.064933E-01 | 1.407599E+00 | -5.401015E+00 | 1.157504E+01 | -1.553488E+01 | 1.323544E+01 | -6.942236E+00 | 2.045456E+00 | -2.592475E-01 |
| 5 | -2.823199 | -1.098995E-01 | 2.048521E+00 | -9.669713E+00 | 2.617796E+01 | -4.463936E+01 | 4.824392E+01 | -3.20552E+01 | 1.195793E+01 | -1.918933E+00 |
| 6 | 0.002702205 | 3.922681E-01 | -1.398952E+00 | 6.926278E+00 | -2.456472E+01 | 5.576366E+01 | -8.104858E+01 | 7.263063E+01 | -3.644101E+01 | 7.817389E+00 |
| 7 | -9.998433 | 3.162086E-01 | -5.01586E-01 | 1.677102E+00 | -4.528724E+00 | 7.634927E+00 | -8.620062E+00 | 6.694424E+00 | -3.269121E+00 | 7.5E-01 |
| 8 | 1.472126 | 1.891167E-02 | -1.542715E-01 | 2.808821E-01 | -2.476616E-01 | 6.001417E-02 | 7.067003E-02 | -6.698237E-02 | 2.238755E-02 | -2.691705E-03 |
| 9 | 0.5182821 | 1.302683E-01 | -3.018548E-01 | 3.028868E-01 | -2.016911E-01 | 1.080638E-01 | -4.864797E-02 | 1.543381E-02 | -2.790345E-03 | 2.10676E-04 |
| 10 | 7.902178 | 7.610052E-02 | -6.163424E-02 | -1.199121E-01 | 2.431349E-01 | -1.907962E-01 | 8.106635E-02 | -1.950349E-02 | 2.496947E-03 | -1.322652E-04 |
| 11 | 3.599682 | -2.007221E-02 | 6.065972E-02 | -9.707002E-02 | 8.017951E-02 | -3.824375E-02 | 1.062054E-02 | -1.573679E-03 | 9.541943E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 2.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
