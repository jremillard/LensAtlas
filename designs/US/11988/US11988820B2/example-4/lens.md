# Miniature camera lens, 6 elements, 5.53 mm, f/1.9

- lens: US11988820B2/example-4
- source: US11988820B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.9
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.53 mm at f/1.9, with a half field of 42.5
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
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4832 | air | stop |
| 2 | 2.0717 | 0.7389 | 1.544 / 55.93 | element 1, asphere |
| 3 | 6.2681 | 0.1037 | air | asphere |
| 4 | 7.0403 | 0.287 | 1.671 / 19.24 | element 2, asphere |
| 5 | 4.1876 | 0.4526 | air | asphere |
| 6 | 17.8482 | 0.4135 | 1.535 / 55.69 | element 3, asphere |
| 7 | 19.9806 | 0.4196 | air | asphere |
| 8 | 4.7024 | 0.3557 | 1.639 / 23.52 | element 4, asphere |
| 9 | 4.2495 | 0.4473 | air | asphere |
| 10 | -86.7437 | 0.8696 | 1.535 / 55.69 | element 5, asphere |
| 11 | -1.8961 | 0.4928 | air | asphere |
| 12 | -9.9298 | 0.5004 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.9415 | 0.3845 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.8236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.02705834 | -1.473582E-02 | 8.35646E-02 | -2.547388E-01 | 4.59085E-01 | -5.131673E-01 | 3.577414E-01 | -1.515709E-01 | 3.56743E-02 | -3.582881E-03 |
| 3 | 1.083732 | -5.167774E-02 | 1.741097E-02 | 6.007293E-03 | 1.761343E-02 | -6.718636E-02 | 8.155795E-02 | -5.085132E-02 | 1.642124E-02 | -2.183043E-03 |
| 4 | 7.938624 | -7.142347E-02 | 3.826748E-02 | 5.408608E-02 | -9.902729E-02 | 7.465611E-02 | -2.282523E-02 | -4.707927E-03 | 5.578827E-03 | -1.196586E-03 |
| 5 | 0 | -2.846864E-02 | 6.569413E-02 | -1.885203E-01 | 6.372562E-01 | -1.19142E+00 | 1.289727E+00 | -8.14008E-01 | 2.792917E-01 | -4.021015E-02 |
| 6 | 0 | -4.035621E-02 | -5.755716E-02 | 1.89724E-01 | -3.308862E-01 | 3.127736E-01 | -1.578868E-01 | 3.303348E-02 | 1.770533E-03 | -1.037406E-03 |
| 7 | 0 | -6.076427E-02 | 2.35294E-02 | -6.563807E-03 | -3.193347E-02 | 5.132521E-02 | -4.194668E-02 | 2.057534E-02 | -5.772655E-03 | 7.301274E-04 |
| 8 | -1.812132 | -6.241899E-02 | -3.973994E-02 | 9.667109E-02 | -9.044853E-02 | 4.708864E-02 | -1.445247E-02 | 2.422641E-03 | -1.721026E-04 | 9.073365E-07 |
| 9 | -2.860738 | -4.734165E-02 | -4.709438E-02 | 7.683168E-02 | -5.839284E-02 | 2.702895E-02 | -8.026437E-03 | 1.48975E-03 | -1.559341E-04 | 6.968699E-06 |
| 10 | 0 | 2.942258E-02 | -3.61752E-02 | 1.17982E-02 | -6.808059E-04 | -8.474622E-04 | 3.16502E-04 | -5.044964E-05 | 3.897629E-06 | -1.192882E-07 |
| 11 | -6.552389 | -8.41641E-03 | 1.142143E-02 | -1.443069E-02 | 7.550987E-03 | -2.017744E-03 | 3.084693E-04 | -2.756824E-05 | 1.350228E-06 | -2.815563E-08 |
| 12 | 3.127362 | -4.23935E-02 | -2.484668E-03 | 4.487098E-03 | -9.977661E-04 | 1.089466E-04 | -6.627126E-06 | 2.159164E-07 | -2.951845E-09 | 0 |
| 13 | -7.455339 | -4.499311E-02 | 1.216991E-02 | -2.536888E-03 | 3.855505E-04 | -4.218955E-05 | 3.183207E-06 | -1.552975E-07 | 4.396502E-09 | -5.477229E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 5.16 mm.
