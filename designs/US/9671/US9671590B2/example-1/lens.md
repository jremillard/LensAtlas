# Miniature camera lens, 5 elements, 3.885 mm

- lens: US9671590B2/example-1
- source: US9671590B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.885
- f_number: 1.86
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.885 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.55991 | 0.64 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 8.99307 | 0.162 | air | asphere |
| 4 | -68.00613 | 0.32 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.72827 | 0.376 | air | asphere |
| 6 | 4.16258 | 0.415 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 17.24976 | 0.521 | air | asphere |
| 8 | -4.25003 | 0.419 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -5.66233 | 0.074 | air | asphere |
| 10 | 1.24948 | 0.544 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.90833 | 0.567 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.563005 | -9.315665E-03 | 6.8677112E-01 | -8.3010733E-01 | 1.5587319E+00 | -8.3277242E+00 | 2.1950992E+01 | -2.596335E+01 |
| 3 | -95.945267 | 5.3452688E-03 | -1.2771812E-01 | 4.5184761E-01 | -1.241299E+00 | 7.6076277E-01 | 2.9534247E+00 | -5.7000033E+00 |
| 4 | -1.91752496 | 2.52108E-02 | -3.1863205E-01 | 5.6522072E-01 | 4.4991762E-03 | -2.2542346E+00 | 2.4154933E+00 | 5.070702E+00 |
| 5 | -1.70332054 | 4.0717722E-02 | -3.7503054E-01 | 1.1956866E+00 | -2.2439481E+00 | 1.8206815E+00 | 1.602301E+00 | -4.1227864E+00 |
| 6 | -141.00364 | -7.8678012E-02 | 7.5961359E-01 | -2.2362499E+00 | 2.7437731E+00 | -2.7964153E-01 | -2.4000051E+00 | -2.1532469E+00 |
| 7 | -0.00071518 | 3.3157598E-02 | -1.022492E-01 | -1.4662191E-02 | 2.4551509E-01 | -7.4117267E-01 | 1.2111541E+00 | -1.8153487E+00 |
| 8 | -67.128708 | -2.6325577E-02 | 4.776628E-01 | -8.7082758E-01 | 1.1277945E+00 | -7.503301E-01 | -3.4688858E-01 | 6.4311663E-01 |
| 9 | -10.3974402 | -2.1298059E-01 | -2.0709244E-01 | 1.2196422E+00 | 1.2862826E+00 | -8.0219147E+00 | 1.2582168E+01 | -9.9304099E+00 |
| 10 | -50.691843 | 3.0433055E-01 | -6.7710927E-01 | -2.4116343E-01 | 1.5196922E+00 | -1.4168644E+00 | 4.3931737E-01 | -1.8405498E-01 |
| 11 | -3.9753541 | 1.7624424E-01 | -1.3314159E+00 | 2.6516925E+00 | -2.996979E+00 | 1.7907063E+00 | -3.5995046E-02 | -7.9297113E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 7.9312283E+00 | 8.0843651E+00 | 2.3578492E+00 | -1.6272391E+01 | 9.8678892E+00 | 4.2543055E-01 | -1.3030601E+00 |
| 3 | 1.2994379E+00 | 4.3640177E+00 | -2.7822758E+00 | -9.1053177E-01 | 6.4716974E-01 | 4.339229E-01 | -2.3715292E-01 |
| 4 | -9.5965108E+00 | -3.5591981E+00 | 1.7155255E+01 | -8.5725042E+00 | -6.117569E+00 | 6.9397336E+00 | -1.7852751E+00 |
| 5 | 3.0390906E+00 | -2.8474884E+00 | 5.2759586E+00 | -5.216331E+00 | 1.8275321E+00 | 4.7378423E-01 | -3.9196321E-01 |
| 6 | 1.123027E+01 | -1.095402E+01 | 2.2098004E+00 | 5.3790225E-01 | 2.5421408E+00 | -2.6311111E+00 | 6.8296089E-01 |
| 7 | 1.7531053E+00 | -3.4956635E-01 | -4.2480231E-01 | -7.7981451E-02 | 1.3432176E-01 | 1.8229E-01 | -1.0945871E-01 |
| 8 | -1.0948005E-01 | -1.9382824E-01 | 2.2966933E-01 | -2.4829162E-01 | 1.6972793E-01 | -5.9588467E-02 | 9.4995395E-03 |
| 9 | 2.8036403E+00 | 1.9162612E+00 | -1.8505842E+00 | 2.3626104E-01 | 3.2879103E-01 | -1.5996992E-01 | 2.2544132E-02 |
| 10 | 2.8898581E-01 | -1.3603927E-01 | -9.5422991E-03 | 2.6766154E-02 | -1.3635445E-02 | 4.7231926E-03 | -7.2578477E-04 |
| 11 | 5.4611529E-01 | -1.2791104E-01 | 1.8647706E-03 | -1.2074949E-02 | 1.233319E-02 | -3.6794777E-03 | 3.7338118E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.885 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.003 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.15.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
