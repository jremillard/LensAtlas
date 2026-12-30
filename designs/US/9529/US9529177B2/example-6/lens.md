# Miniature camera lens, 5 elements, 3.95 mm, f/2.4

- lens: US9529177B2/example-6
- source: US9529177B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.4
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.95 mm at f/2.4, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.9390 | 0.6893 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.5746 | 0.0999 | air | asphere |
| 4 | -6.2191 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 7.9919 | 0.5595 | air | asphere |
| 6 | -1.0892 | 0.5146 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.8520 | 0.2423 | air | asphere |
| 8 | -29.1286 | 0.55 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 4.9895 | 0.4839 | air | asphere |
| 10 | -3.6571 | 0.25 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 239.3851 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.3762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|
| 2 | -0.22304502 | -2.9551077E-02 | 1.0309419E-01 | -6.5677972E-01 | 1.0258594E+00 | -6.5801447E-01 |
| 3 | -0.30057762 | -1.2440554E-02 | -1.5518575E-01 | -1.6129845E-01 | 3.6931689E-01 | -1.9957325E-01 |
| 4 | 12.233602 | -2.3948928E-02 | 1.1180756E+00 | -2.8767166E+00 | 2.7663494E+00 | -8.5856217E-01 |
| 5 | -11.000009 | 1.9247044E-01 | 1.7546528E-01 | -4.4298715E-01 | 1.7977885E-01 | 9.3567029E-02 |
| 6 | -2.0940725 | 8.4326317E-02 | -3.1517586E-01 | 5.520098E-01 | -2.0309132E-01 | -4.6908247E-02 |
| 7 | -5.455796 | -7.519015E-01 | 1.3976994E+00 | -1.3659622E+00 | 9.4719883E-01 | -2.9921746E-01 |
| 8 | 0 | 2.9381315E-01 | -7.3617988E-01 | 6.938294E-01 | -2.9055421E-01 | 3.9192512E-02 |
| 9 | -2.3081527 | -1.8579859E-01 | -9.0922748E-03 | 2.1025333E-01 | -1.4007642E-01 | 2.7002884E-02 |
| 10 | -10.9845752 | -6.9022574E-03 | -1.140698E-02 | 1.6879426E-02 | -4.2448075E-03 | 7.6853111E-05 |
| 11 | 9.000009 | 5.87881E-02 | -3.0349591E-02 | -3.028372E-02 | 2.3286558E-02 | -4.1204174E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 5.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
