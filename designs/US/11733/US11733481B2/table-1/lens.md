# Camera lens, 5 elements, 11.813 mm, f/2.4

- lens: US11733481B2/table-1
- source: US11733481B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.813
- f_number: 2.4
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 11.813 mm at f/2.4, with a half field of 16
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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.076 | air | stop in the patent, stop |
| 2 | 3.191 | 1.436 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -16.602 | 0.654 | air | 2 in the patent, asphere |
| 4 | 40.364 | 0.296 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.544 | 1.199 | air | 4 in the patent, asphere |
| 6 | -48.863 | 0.469 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 17.641 | 2.652 | air | 6 in the patent, asphere |
| 8 | -15.957 | 0.748 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -4.976 | 0.03 | air | 8 in the patent, asphere |
| 10 | 35.848 | 0.28 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.136 | 0.459 | air | 10 in the patent, asphere |
| 12 | infinity | 0.229 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 1.949 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36658 | 1.0246E-03 | 5.1392E-05 | -1.9011E-05 | 9.7435E-06 | -4.3875E-06 | 1.1787E-06 | -1.9246E-07 |
| 3 | -34.043 | 6.1467E-03 | -1.7865E-03 | 4.7513E-04 | -1.1166E-04 | 2.2124E-05 | -3.4018E-06 | 3.6273E-07 |
| 4 | -99 | 2.2719E-02 | -1.3523E-02 | 8.7513E-03 | -4.4252E-03 | 1.747E-03 | -4.9995E-04 | 9.4291E-05 |
| 5 | 4.4867 | 1.7096E-02 | -1.2646E-02 | 1.0359E-02 | -5.9757E-03 | 2.6639E-03 | -8.0059E-04 | 1.3516E-04 |
| 6 | 99 | 2.8557E-02 | 4.8354E-04 | 1.5832E-03 | -1.2911E-03 | 8.3228E-04 | -3.7273E-04 | 1.0424E-04 |
| 7 | 61.666 | 3.0107E-02 | 1.6701E-03 | -1.3362E-04 | 8.0165E-04 | -6.7404E-04 | 3.4516E-04 | -1.0683E-04 |
| 8 | 17.601 | 1.0216E-03 | -2.9187E-03 | 5.5489E-05 | 4.5791E-04 | -3.0579E-04 | 1.0015E-04 | -1.8469E-05 |
| 9 | -0.41369 | -5.9988E-03 | 1.4022E-03 | -4.2147E-05 | -2.1457E-04 | -1.437E-06 | 3.0789E-05 | -8.8061E-06 |
| 10 | -99 | -1.0752E-01 | 5.1569E-02 | -1.5674E-02 | 2.5999E-03 | -9.1737E-05 | -4.8457E-05 | 9.4575E-06 |
| 11 | -20.4 | -7.2651E-02 | 3.8297E-02 | -1.4555E-02 | 3.8734E-03 | -7.1718E-04 | 8.9701E-05 | -7.2057E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.7307E-08 | -6.6568E-10 |
| 3 | -2.3122E-08 | 6.4851E-10 |
| 4 | -1.0323E-05 | 4.9425E-07 |
| 5 | -8.7728E-06 | -3.0949E-07 |
| 6 | -1.6243E-05 | 1.0578E-06 |
| 7 | 1.9288E-05 | -1.6557E-06 |
| 8 | 1.8333E-06 | -7.537E-08 |
| 9 | 1.0066E-06 | -4.1983E-08 |
| 10 | -7.2421E-07 | 2.1071E-08 |
| 11 | 3.3453E-07 | -6.7959E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.813 | mm | 0.0473 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.0 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
