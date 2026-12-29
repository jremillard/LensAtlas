# Miniature camera lens, 5 elements, 4.21 mm

- lens: US8982478B2/example-3
- source: US8982478B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.4
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.6188 | 0.725 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 76.0068 | 0.117 | air | asphere |
| 4 | -12.2095 | 0.322 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.1487 | 0.29 | air | asphere |
| 6 | 2.9313 | 0.311 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 4.3759 | 0.513 | air | asphere |
| 8 | -3.0842 | 0.365 | 1.61399 / 25.48 | element 4, asphere |
| 9 | -4.2231 | 0.129 | air | asphere |
| 10 | 1.1536 | 0.487 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.0541 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.686 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -23.0815 | -2.50066E-02 | 8.24533E-01 | -8.30524E-01 | 1.38744E+00 | -1.58256E+01 | 6.16694E+01 | -1.17746E+02 |
| 3 | -6946.7 | -1.24651E-02 | -9.65413E-03 | 3.3907E-01 | -1.93901E+00 | 4.09619E+00 | -3.48098E+00 | 1.36428E+00 |
| 4 | -92.5318 | 5.61537E-03 | -4.83347E-02 | -1.1668E-01 | 1.85709E+00 | -7.51091E+00 | 1.43604E+01 | -1.05118E+01 |
| 5 | -1.160568 | 3.41394E-02 | -2.24492E-01 | 6.03668E-01 | -8.58678E-01 | 5.5983E-01 | 5.34062E-01 | -1.03118E+00 |
| 6 | -80.758 | -7.1836E-02 | 9.09845E-01 | -2.66736E+00 | 3.74869E+00 | -3.25249E+00 | 1.54662E+00 | -1.48394E+00 |
| 7 | -42.2637 | 2.22371E-02 | -1.31216E-01 | 8.39061E-01 | -1.99082E+00 | 1.0855E+00 | 6.80148E-01 | 6.059E-01 |
| 8 | -87.5094 | -1.59372E-01 | 7.27964E-01 | -1.07422E+00 | 1.18665E+00 | -6.92677E-01 | -8.98719E-01 | 8.96428E-01 |
| 9 | -21.1883 | -2.91632E-02 | -4.57578E-01 | 1.66879E+00 | 2.19921E-01 | -7.70032E+00 | 1.44666E+01 | -1.40306E+01 |
| 10 | -36.5986 | 5.91101E-01 | -7.85912E-01 | -1.53963E-01 | 8.77827E-01 | -5.54387E-01 | -1.9358E-01 | 3.50534E-01 |
| 11 | -4.642 | 2.49563E-01 | -1.39289E+00 | 3.47532E+00 | -5.43179E+00 | 5.00594E+00 | -2.42302E+00 | 3.07306E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19155E+02 | -5.35288E+01 | 2.53061E+00 | -1.2648E+01 | 3.0824E+01 | -1.98714E+01 | 4.23842E+00 |
| 3 | -5.36061E+00 | 1.10799E+01 | -6.52196E+00 | -2.15734E+00 | 2.82512E+00 | 3.09973E-01 | -6.10098E-01 |
| 4 | -3.03415E+00 | -6.13093E-01 | 2.31587E+01 | -2.77687E+01 | 9.72748E+00 | 1.92838E+00 | -1.43792E+00 |
| 5 | 7.42587E-01 | -1.87251E+00 | 3.04566E+00 | -1.63523E+00 | -2.73043E-01 | 6.818E-01 | -2.6194E-01 |
| 6 | 4.98099E+00 | -5.92087E+00 | -8.41732E-02 | 4.81137E+00 | -3.49593E+00 | 1.12499E+00 | -2.08104E-01 |
| 7 | -2.48521E+00 | 9.99903E-01 | 7.49706E-01 | -4.23857E-01 | 7.38633E-02 | -1.9571E-01 | 1.06071E-01 |
| 8 | 1.01173E+00 | -1.1658E+00 | -3.36096E-01 | 6.92881E-01 | -1.66863E-01 | -4.64195E-02 | 1.82721E-02 |
| 9 | 9.87604E+00 | -8.98558E+00 | 1.06707E+01 | -9.53724E+00 | 5.18913E+00 | -1.53799E+00 | 1.90728E-01 |
| 10 | -1.14058E-01 | 1.96864E-02 | -2.05452E-02 | 6.18017E-03 | 2.35002E-03 | -1.17051E-03 | 1.08458E-04 |
| 11 | 1.43175E-01 | 8.79535E-02 | -1.39558E-01 | 5.22153E-02 | -4.83535E-03 | -1.24946E-03 | 2.34438E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.42 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
