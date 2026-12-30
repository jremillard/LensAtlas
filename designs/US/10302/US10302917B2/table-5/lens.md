# Miniature camera lens, 6 elements, 1.46 mm, f/2.48

- lens: US10302917B2/table-5
- source: US10302917B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.48
- half_field_deg: 72.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACE SOLUTECH CO., LTD. from the patent "Super wide-angle lens and imaging
device including the same". It has 6 elements and 12 aspheric surfaces. The focal length is 1.46 mm
at f/2.48, with a half field of 72.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.02 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.06469 | 0.22756 | 1.53175 / 55.85588 | element 1, asphere |
| 2 | 0.70606 | 0.53807 | air | asphere |
| 3 | 4.30203 | 0.52697 | 1.53175 / 55.85588 | element 2, asphere |
| 4 | -4.41575 | 0.04 | air | asphere |
| 5 | infinity | -0.00994 | air | stop |
| 6 | 1.80965 | 0.51593 | 1.53175 / 55.85588 | element 3, asphere |
| 7 | -1.33637 | 0.13112 | air | asphere |
| 8 | 15.50065 | 0.204 | 1.65041 / 21.47439 | element 4, asphere |
| 9 | 1.65713 | 0.41656 | air | asphere |
| 10 | -3.65019 | 0.72385 | 1.5441 / 56.09278 | element 5, asphere |
| 11 | -0.72467 | 0.03 | air | asphere |
| 12 | 1.03955 | 0.3 | 1.63916 / 23.5165 | element 6, asphere |
| 13 | 0.55121 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.19733 |  |
| 15 | infinity | 0.36088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.5124E-01 | -5.2511E-01 | 1.8448E-01 | 4.787E-02 | -2.709E-02 | 0 |
| 2 | -0.1545 | 4.3521E-01 | 4.8091E-01 | -7.16396E+00 | 2.216145E+01 | -4.056551E+01 | 2.646525E+01 |
| 3 | 30.90326 | 5.741E-02 | 1.0987E-01 | -3.8028E-01 | 8.4589E-01 | -2.90389E+00 | 2.25426E+00 |
| 4 | 0 | -5.6872E-01 | 4.80136E+00 | -2.881584E+01 | 1.1064849E+02 | -2.3429303E+02 | 1.9536103E+02 |
| 6 | -7.64547 | -5.6657E-01 | 5.52584E+00 | -4.406239E+01 | 2.0946689E+02 | -5.9195284E+02 | 7.119497E+02 |
| 7 | 2.55527 | -4.505E-01 | 2.26504E+00 | -7.94367E+00 | 1.6285E+01 | -2.178641E+01 | 1.29108E+01 |
| 8 | 0 | -1.17945E+00 | 3.22261E+00 | -3.73959E+00 | -9.73117E+00 | 3.284894E+01 | -2.627671E+01 |
| 9 | 1.67724 | -7.9199E-01 | 2.23504E+00 | -3.90951E+00 | 3.17544E+00 | -3.26E-01 | -7.7171E-01 |
| 10 | 10.82727 | 1.9168E-01 | -6.5829E-01 | 1.2474E+00 | -1.30376E+00 | 7.8688E-01 | -2.0992E-01 |
| 11 | -0.82551 | 4.7806E-01 | -5.1946E-01 | 3.7794E-01 | -1.4927E-01 | 8.59E-02 | -3.255E-02 |
| 12 | -10.44873 | -1.6635E-01 | -1.2514E-01 | 1.7437E-01 | -7.213E-02 | 1.339E-02 | -9.6E-04 |
| 13 | -4.20005 | -2.1646E-01 | 1.3381E-01 | -6.312E-02 | 1.804E-02 | -2.65E-03 | 1.5E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.00683 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.36088 | mm | 0.029 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The F-number, the field and the focal length were added in the second check from the text of the
  patent.
