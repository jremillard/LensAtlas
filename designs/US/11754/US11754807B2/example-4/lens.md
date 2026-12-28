# Miniature camera lens, 4 elements, 2.49 mm, f/2.2

- lens: US11754807B2/example-4
- source: US11754807B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 4
elements and 8 aspheric surfaces. The focal length is 2.49 mm at f/2.2, with a half field of 39.2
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.2214 | 0.3582 | 1.544 / 55.93 | element 1, asphere |
| 3 | 4.1398 | 0.2707 | air | asphere |
| 4 | -20.3883 | 0.2936 | 1.671 / 19.24 | element 2, asphere |
| 5 | 10.4024 | 0.1366 | air | asphere |
| 6 | -1.5273 | 0.4813 | 1.535 / 55.69 | element 3, asphere |
| 7 | -0.6945 | 0.03 | air | asphere |
| 8 | 1.3903 | 0.38 | 1.535 / 55.69 | element 4, asphere |
| 9 | 0.6306 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.7069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5708032 | 5.375971E-01 | -1.587157E+01 | 2.567906E+02 | -2.557248E+03 | 1.611617E+04 | -6.472253E+04 | 1.605154E+05 |
| 3 | -0.01951406 | -9.214543E-02 | -8.103435E+00 | 1.67745E+02 | -2.083821E+03 | 1.549265E+04 | -7.092083E+04 | 1.958281E+05 |
| 4 | 6.728139 | -1.068658E+00 | 8.913027E+00 | -1.046275E+02 | 2.605856E+02 | 4.638029E+03 | -5.048121E+04 | 2.229619E+05 |
| 5 | 65.98646 | -4.741737E-01 | 6.933067E+00 | -9.987711E+01 | 8.263281E+02 | -4.330121E+03 | 1.43966E+04 | -2.947032E+04 |
| 6 | 0.855446 | 4.384846E-01 | 1.254507E+00 | -6.20959E+00 | 2.12102E+01 | -5.041536E+01 | 6.478168E+01 | -3.209583E+01 |
| 7 | -6.206285 | -3.997193E+00 | 3.842307E+01 | -2.603389E+02 | 1.224483E+03 | -3.901635E+03 | 8.235683E+03 | -1.094051E+04 |
| 8 | -60 | -1.835448E+00 | 1.438755E+01 | -8.174367E+01 | 2.997097E+02 | -7.199751E+02 | 1.12379E+03 | -1.094626E+03 |
| 9 | -5.852191 | -6.968965E-01 | 2.025294E+00 | -5.122504E+00 | 9.112584E+00 | -1.094663E+01 | 8.617647E+00 | -4.239675E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.243029E+05 | 1.351544E+05 |
| 3 | -2.994842E+05 | 1.950918E+05 |
| 4 | -4.765353E+05 | 4.052004E+05 |
| 5 | 3.393274E+04 | -1.682114E+04 |
| 6 | 0 | 0 |
| 7 | 8.231888E+03 | -2.664944E+03 |
| 8 | 6.026591E+02 | -1.427368E+02 |
| 9 | 1.177557E+00 | -1.404405E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 2.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.04623): the printed surfaces give about 2.05 at 39.2
  degrees; ih 2.1 is the design image circle (coefficients match the table).
