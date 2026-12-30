# Wide-angle lens, 5 elements, 1.75 mm, f/2.07

- lens: US11500182B2/example-4
- source: US11500182B2
- example: Example 4, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- f_number: 2.07
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.75 mm at f/2.07, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.0602 | 0.3492 | 1.661 / 20.353 | element 1, asphere |
| 2 | 1.5930 | 0.5751 | air | asphere |
| 3 | 8.8363 | 0.5862 | 1.544 / 56.113 | element 2, asphere |
| 4 | -1.5141 | 0.1063 | air | asphere |
| 5 | 2.5048 | 0.23 | 1.661 / 20.353 | element 3, asphere |
| 6 | 1.6899 | 0.1106 | air | asphere |
| 7 | 37.3602 | 0.95 | 1.544 / 56.113 | element 4, asphere |
| 8 | -0.7191 | 0.03 | air | asphere |
| 9 | 1.3112 | 0.35 | 1.661 / 20.353 | element 5, asphere |
| 10 | 0.5551 | 0.3577 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.197 | filter or cover glass |
| 12 | infinity | 0.6391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.42382E-01 | -6.2039E-02 | -8.8683E-02 | 2.22032E-01 | -1.47657E-01 | 2.7293E-02 | 0 |
| 2 | 0 | 4.66606E-01 | 2.06024E-01 | 4.2404E-01 | -5.068666E+00 | 1.8481333E+01 | -1.8736071E+01 | 0 |
| 3 | -96.80463 | -1.71925E-01 | 9.2698E-02 | -4.927126E+00 | 2.4940776E+01 | -7.4903367E+01 | 7.964886E+01 | 0 |
| 4 | 1.8576 | -6.04529E-01 | 2.469228E+00 | -9.356664E+00 | 2.1688561E+01 | -2.8037262E+01 | 1.3103807E+01 | 0 |
| 5 | 0 | -8.86692E-01 | 2.268378E+00 | -5.237799E+00 | 8.608267E+00 | -8.04341E+00 | 3.140271E+00 | 0 |
| 6 | -1.83097 | -3.81078E-01 | 5.89971E-01 | -3.93627E-01 | 7.75827E-01 | -5.19579E-01 | 1.48324E-01 | 0 |
| 7 | 99 | 2.8563E-01 | -5.8226E-01 | 9.42864E-01 | -9.42664E-01 | 5.62125E-01 | -1.43887E-01 | 0 |
| 8 | -0.77126 | 7.03664E-01 | -1.409937E+00 | 2.444889E+00 | -2.584995E+00 | 1.559771E+00 | -3.80011E-01 | 0 |
| 9 | 0 | -7.3967E-01 | 6.64995E-01 | -1.13512E+00 | 1.533753E+00 | -1.356597E+00 | 6.47281E-01 | -1.25703E-01 |
| 10 | -3.78121 | -2.54505E-01 | 1.77839E-01 | -9.3895E-02 | 3.0426E-02 | -5.865E-03 | 5.96E-04 | -2.4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.007 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 2.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rays more than 20 degrees off the axis do not meet well. A term of surface 6 seems to be
  misprinted: with A8 near -0.77 in place of -0.393627 they meet (example 3 has -0.829). The printed
  value is kept.
- Stop: the patent says that the stop is between the first and the second lens and prints no
  distance. It is taken at the first surface of the second lens.
