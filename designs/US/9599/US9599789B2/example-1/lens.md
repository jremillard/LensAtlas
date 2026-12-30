# Miniature camera lens, 5 elements, 0.897 mm, f/2.98

- lens: US9599789B2/example-1
- source: US9599789B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.897
- f_number: 2.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 5 elements and 6 aspheric surfaces. The focal length is 0.897 mm at f/2.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.11182 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.00837 | 1.4 | 1.801 / 34.97 | element 1 |
| 2 | 4.0025 | 2.56012 | air |  |
| 3 | -1.11949 | 1.1 | 1.53331 / 55.89 | element 2, asphere |
| 4 | 19.17052 | 0.44392 | air | asphere |
| 5 | 1.92127 | 1.63858 | 1.61399 / 25.53 | element 3, asphere |
| 6 | -9.05669 | 0.22364 | air | asphere |
| 7 | infinity | 0.26585 | air | stop |
| 8 | -51.21157 | 0.19999 | 1.61399 / 25.53 | element 4, asphere |
| 9 | 2.5 | 1.39097 | 1.53391 / 55.89 | element 5 |
| 10 | -1.04814 | 1.5 | air | asphere |
| 11 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.01349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.4777159E-01 | -9.3768232E-02 | 8.6882617E-03 | -6.3669379E-04 | -3.0307945E-03 | 1.4047834E-03 | 1.1761894E-04 |
| 4 | -1 | 7.0330361E-01 | -6.1524489E-01 | 3.4047821E-01 | 4.2486245E-01 | -9.5608106E-02 | -3.2961291E-01 | -7.5296742E-02 |
| 5 | -1 | 2.8402519E-01 | -3.6214859E-01 | 3.3705968E-01 | 8.1354814E-02 | -3.7671674E-01 | 2.8727218E-01 | -9.7273002E-02 |
| 6 | -1 | -3.5282441E-02 | 2.203495E-01 | -2.6775249E-01 | -1.610214E-01 | 4.9665734E-01 | -3.7493467E-01 | 1.8478825E-02 |
| 8 | -1 | -1.1626986E-01 | 1.1900308E+00 | -8.3082043E+00 | 2.7110213E+01 | -5.268852E+01 | 1.0111172E+02 | -3.2239884E+02 |
| 10 | -1 | 4.5806684E-02 | -6.3459192E-01 | 2.3548128E+00 | -3.8668312E+00 | 1.7953687E+00 | 1.0116339E+00 | 1.0754118E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.710861E-05 | -1.1475705E-05 | -2.9185795E-06 | -1.4212873E-06 | 9.0021277E-07 | -4.5183816E-08 | 3.4283322E-08 |
| 4 | 8.4009406E-02 | 6.4614154E-02 | -8.8853164E-03 | 1.7241785E-02 | -7.5158723E-03 | -3.1171951E-03 | -7.5547362E-03 |
| 5 | 2.9479427E-02 | -2.8523492E-02 | 5.5459384E-03 | -6.1104054E-03 | 3.9724733E-03 | 3.7599971E-03 | 1.334221E-03 |
| 6 | -4.2894826E-01 | 4.2643478E-01 | 8.8392736E-01 | -1.3970182E+00 | 7.672369E-01 | -3.348602E-01 | 4.4711171E-01 |
| 8 | 6.2736742E+02 | 8.827117E+02 | -6.8106702E+03 | 1.1361002E+04 | -4.3452542E+03 | 3.8967801E+03 | -2.8341829E+04 |
| 10 | -1.4822301E+00 | -4.75376E+00 | 6.3219571E+00 | -1.4434934E+00 | -1.9690042E-02 | -6.036706E-01 | 5.5001026E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.8803282E-09 | -4.6690012E-09 | -5.8659603E-10 | 2.5241431E-10 |
| 4 | 1.6795484E-03 | 5.6153744E-04 | 1.2319302E-03 | -5.1443141E-04 |
| 5 | -2.9687676E-03 | 5.6356413E-05 | -2.6971334E-04 | 4.4254667E-04 |
| 6 | -5.6435481E-01 | 1.1448305E+00 | -9.1234912E-02 | -6.0334621E-01 |
| 8 | 1.5010206E+04 | 6.766677E+04 | -9.9396762E+04 | 3.9883631E+04 |
| 10 | -3.5746987E-01 | 6.824728E-01 | -2.428495E-01 | 1.2240875E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.897 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
