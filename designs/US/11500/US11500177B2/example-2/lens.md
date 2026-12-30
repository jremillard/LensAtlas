# Miniature camera lens, 5 elements, 7.48 mm, f/2.4

- lens: US11500177B2/example-2
- source: US11500177B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 2 | 1.7743 | 1.1484 | 1.544 / 55.93 | element 1, asphere |
| 3 | -11.3233 | 0.1579 | air | asphere |
| 4 | 13.8631 | 0.5295 | 1.671 / 19.24 | element 2, asphere |
| 5 | 2.4768 | 0.4607 | air | asphere |
| 6 | -6.6685 | 0.3 | 1.544 / 55.93 | element 3, asphere |
| 7 | 7.2332 | 1.9736 | air | asphere |
| 8 | -4.5564 | 0.5529 | 1.671 / 19.24 | element 4, asphere |
| 9 | -2.1084 | 0.05 | air | asphere |
| 10 | -1.8841 | 0.39 | 1.544 / 55.93 | element 5, asphere |
| 11 | -4.5479 | 0.2 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4540844 | -5.599955E-02 | 2.47529E-01 | -5.632209E-01 | 7.966049E-01 | -7.179478E-01 | 4.132489E-01 | -1.471218E-01 | 2.952507E-02 | -2.558869E-03 |
| 3 | -4.18846 | -9.188089E-02 | 5.412972E-01 | -1.306668E+00 | 1.892471E+00 | -1.755519E+00 | 1.048536E+00 | -3.901997E-01 | 8.23281E-02 | -7.526543E-03 |
| 4 | 73.70623 | -1.250696E-01 | 8.073263E-01 | -2.383797E+00 | 4.282126E+00 | -4.9384E+00 | 3.671259E+00 | -1.699862E+00 | 4.45826E-01 | -5.060395E-02 |
| 5 | -23.77146 | -1.854253E-01 | 4.051933E+00 | -2.483837E+01 | 9.048466E+01 | -2.075307E+02 | 3.025445E+02 | -2.71605E+02 | 1.36834E+02 | -2.957525E+01 |
| 6 | -69.44394 | 1.559019E-01 | 7.490225E-02 | -1.447909E+00 | 6.65172E+00 | -1.646466E+01 | 2.426647E+01 | -2.125443E+01 | 1.024333E+01 | -2.096625E+00 |
| 7 | 24.77963 | 2.943298E-01 | -9.41912E-01 | 4.59993E+00 | -1.433768E+01 | 2.809507E+01 | -3.466774E+01 | 2.606074E+01 | -1.08363E+01 | 1.901621E+00 |
| 8 | -27.24213 | -3.776483E-02 | 1.008855E-01 | -3.12953E-01 | 4.882079E-01 | -4.220682E-01 | 2.101116E-01 | -6.020403E-02 | 9.278633E-03 | -5.984636E-04 |
| 9 | -2.147926 | 1.139212E-01 | -1.080951E-01 | -1.966537E-01 | 4.527111E-01 | -3.812489E-01 | 1.706519E-01 | -4.32038E-02 | 5.885486E-03 | -3.377039E-04 |
| 10 | -2.592114 | 1.772529E-01 | -4.160946E-01 | 4.221001E-01 | -2.314538E-01 | 7.279666E-02 | -1.202652E-02 | 5.327673E-04 | 1.178535E-04 | -1.330427E-05 |
| 11 | 3.553361 | 1.863397E-02 | -1.673438E-01 | 3.231067E-01 | -3.17537E-01 | 1.821514E-01 | -6.302003E-02 | 1.295951E-02 | -1.461512E-03 | 6.978484E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
