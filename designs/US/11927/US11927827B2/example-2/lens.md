# Miniature camera lens, 5 elements, 8.11 mm, f/2.4

- lens: US11927827B2/example-2
- source: US11927827B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.11
- f_number: 2.4
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 8.11 mm at f/2.4, with a half field of 17.5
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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8062 | air | stop |
| 2 | 1.9251 | 1.2018 | 1.535 / 55.69 | element 1, asphere |
| 3 | 143.3499 | 0.0824 | air | asphere |
| 4 | 2.5823 | 0.3179 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.7637 | 0.5456 | air | asphere |
| 6 | -3.5700 | 0.4977 | 1.614 / 25.59 | element 3, asphere |
| 7 | -23.7354 | 2.1147 | air | asphere |
| 8 | -8.8984 | 0.3405 | 1.535 / 55.69 | element 4, asphere |
| 9 | 5.9717 | 0.198 | air | asphere |
| 10 | -176.9727 | 0.8796 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.2544 | 0.71 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.1014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1890607 | 3.298116E-03 | -1.958502E-03 | 6.713723E-04 | 4.012442E-03 | -7.575741E-03 | 6.207611E-03 | -2.705575E-03 | 6.132612E-04 | -5.768452E-05 |
| 3 | 0.01448191 | -4.157275E-02 | 5.463318E-02 | 5.571191E-03 | -8.821529E-02 | 1.164033E-01 | -7.978158E-02 | 3.131366E-02 | -6.653051E-03 | 5.938009E-04 |
| 4 | -0.3859441 | -5.926374E-02 | -1.643789E-01 | 8.02097E-01 | -1.62384E+00 | 2.014289E+00 | -1.586895E+00 | 7.693791E-01 | -2.093885E-01 | 2.452765E-02 |
| 5 | -1.162909 | 5.243479E-03 | -3.973808E-01 | 2.066551E+00 | -5.517752E+00 | 9.642688E+00 | -1.090871E+01 | 7.737691E+00 | -3.141232E+00 | 5.595529E-01 |
| 6 | -9.733415 | 8.560153E-02 | -1.95516E-01 | 1.118916E+00 | -3.539385E+00 | 7.09192E+00 | -9.005962E+00 | 7.011202E+00 | -3.051727E+00 | 5.687071E-01 |
| 7 | 9.88033 | 1.22787E-01 | -1.824094E-03 | -7.566622E-02 | 6.687344E-01 | -2.030951E+00 | 3.212287E+00 | -2.851026E+00 | 1.341106E+00 | -2.560279E-01 |
| 8 | -9.998139 | -8.816667E-02 | 1.321126E-01 | -1.40839E-01 | 9.673623E-02 | -4.263617E-02 | 1.205241E-02 | -2.119034E-03 | 2.111367E-04 | -9.088146E-06 |
| 9 | 2.382937 | -9.302316E-02 | 4.445999E-02 | -9.394744E-03 | -5.473187E-03 | 4.645052E-03 | -1.498614E-03 | 2.553662E-04 | -2.327866E-05 | 9.320959E-07 |
| 10 | 7.90852 | 8.243553E-03 | -8.821769E-02 | 1.005857E-01 | -6.037781E-02 | 2.174843E-02 | -4.824577E-03 | 6.433354E-04 | -4.71433E-05 | 1.455259E-06 |
| 11 | 0.3993866 | 9.88891E-03 | -3.244649E-02 | 2.24654E-02 | -7.903449E-03 | 1.543717E-03 | -1.610545E-04 | 7.658624E-06 | -8.141571E-08 | -8.070502E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.11 | mm | 0.0324 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 2.56 | mm | 0.0256 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
