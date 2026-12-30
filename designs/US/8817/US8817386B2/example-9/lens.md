# Miniature camera lens, 4 elements, 3.92 mm, f/2.6

- lens: US8817386B2/example-9
- source: US8817386B2
- example: Example 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.6
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.92 mm at f/2.6, with a half field
of 34.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop |
| 2 | 1.334780 | 0.475 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.527200 | 0.12 | air | asphere |
| 4 | 42.680300 | 0.255 | 1.650 / 21.4 | element 2, asphere |
| 5 | 3.702800 | 0.461 | air | asphere |
| 6 | -2.305520 | 0.603 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.414430 | 0.797 | air | asphere |
| 8 | -22.988500 | 0.71 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.554530 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.6619 | 2.99792E-01 | -1.62817E-01 | 1.38292E-02 | 5.28288E-01 | -3.80836E-01 | -7.43751E-01 | 1.05267E+00 |
| 3 | -1 | -3.07069E-02 | 8.75504E-02 | -2.49149E-01 | 1.75943E+00 | -3.84125E+00 | 2.61469E+00 | 2.40961E-01 |
| 4 | 0 | -7.04884E-02 | 1.89658E-01 | 2.87419E-01 | -2.33998E+00 | 4.63466E+00 | -4.67893E+00 | 1.72248E+00 |
| 5 | -5.17043 | 7.41528E-02 | 9.62061E-02 | 2.46065E-01 | -6.76126E-01 | 9.30864E-01 | -1.89636E+00 | 1.80451E+00 |
| 6 | -2.79014 | -1.60019E-01 | 4.6218E-02 | -1.43526E-01 | 3.53564E-01 | -4.62743E-01 | 5.32154E-01 | -5.96408E-01 |
| 7 | -1.3812 | -1.43048E-01 | 0 | -4.3561E-01 | 5.78055E-01 | -3.13413E-01 | 1.64137E-02 | 0 |
| 8 | 0.960408 | -1.95562E-01 | 0 | -2.63385E-02 | 1.25973E-02 | 2.54031E-03 | -3.69422E-03 | 0 |
| 9 | -0.660496 | -1.53942E-01 | 0 | -2.13895E-02 | 5.87288E-03 | -8.94222E-04 | 4.45568E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 4.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
