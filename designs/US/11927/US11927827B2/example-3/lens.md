# Miniature camera lens, 5 elements, 8.11 mm, f/2.4

- lens: US11927827B2/example-3
- source: US11927827B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | infinity | -0.8458 | air | stop |
| 2 | 1.9055 | 1.2185 | 1.535 / 55.69 | element 1, asphere |
| 3 | 127.7809 | 0.079 | air | asphere |
| 4 | 2.6626 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.8364 | 0.5227 | air | asphere |
| 6 | -3.3732 | 0.4922 | 1.614 / 25.59 | element 3, asphere |
| 7 | -21.7840 | 2.074 | air | asphere |
| 8 | -16.1600 | 0.34 | 1.535 / 55.69 | element 4, asphere |
| 9 | 5.2630 | 0.2715 | air | asphere |
| 10 | -38.3493 | 0.8807 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.2914 | 0.4272 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.3838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1939492 | 2.353183E-03 | 2.340319E-03 | -8.72423E-03 | 1.623872E-02 | -1.710201E-02 | 1.066761E-02 | -3.923671E-03 | 7.879335E-04 | -6.748734E-05 |
| 3 | 0.01274648 | -6.584608E-02 | 1.659053E-01 | -2.227372E-01 | 1.880707E-01 | -9.821835E-02 | 2.851998E-02 | -3.039126E-03 | -4.27861E-04 | 1.023035E-04 |
| 4 | -0.3118118 | -1.193395E-01 | 1.349921E-01 | 6.236344E-02 | -4.676992E-01 | 8.029525E-01 | -7.3867E-01 | 3.892009E-01 | -1.108515E-01 | 1.331426E-02 |
| 5 | -1.333085 | -6.439769E-02 | 9.683063E-02 | 1.430563E-01 | -6.550521E-01 | 1.44821E+00 | -1.856286E+00 | 1.460682E+00 | -6.688877E-01 | 1.389305E-01 |
| 6 | -7.654769 | 9.067543E-02 | -2.716232E-01 | 1.588394E+00 | -5.183845E+00 | 1.048739E+01 | -1.329768E+01 | 1.027345E+01 | -4.422068E+00 | 8.132758E-01 |
| 7 | 9.878465 | 1.433454E-01 | -2.059356E-01 | 1.00382E+00 | -2.73136E+00 | 4.581497E+00 | -4.822704E+00 | 3.084806E+00 | -1.090528E+00 | 1.655328E-01 |
| 8 | -9.998771 | -6.750083E-02 | 5.726445E-02 | -6.202304E-02 | 5.507161E-02 | -3.222748E-02 | 1.176153E-02 | -2.567769E-03 | 3.057146E-04 | -1.520615E-05 |
| 9 | 0.2040763 | -5.421218E-02 | -1.957552E-02 | 2.936542E-02 | -1.255083E-02 | 1.535609E-03 | 4.353171E-04 | -1.655543E-04 | 1.929158E-05 | -7.422102E-07 |
| 10 | 7.907961 | 2.286156E-02 | -7.80044E-02 | 6.444665E-02 | -2.659991E-02 | 5.404292E-03 | -2.748792E-04 | -8.964975E-05 | 1.642503E-05 | -8.447654E-07 |
| 11 | 0.6357514 | 1.044889E-02 | -3.165255E-02 | 2.168179E-02 | -7.559197E-03 | 1.461337E-03 | -1.509269E-04 | 7.112294E-06 | -7.468412E-08 | -5.833524E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.11 | mm | 0.0324 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 2.56 | mm | 0.0256 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
