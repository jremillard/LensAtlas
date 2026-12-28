# Camera lens, 6 elements, 10.274 mm, f/2.41

- lens: US11960061B2/table-1
- source: US11960061B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.274
- f_number: 2.41
- half_field_deg: 18.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 10.274 mm at f/2.41, with a half field of
18.65 degrees.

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
- Half field: 18.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.676 | air | stop in the patent, stop |
| 2 | 2.906 | 1.308 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -18.31 | 0.763 | air | 2 in the patent, asphere |
| 4 | -5.433 | 0.288 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 21.515 | 1.05 | air | 4 in the patent, asphere |
| 6 | 6.151 | 0.25 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 4.492 | 1.995 | air | 6 in the patent, asphere |
| 8 | -7.551 | 0.275 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -4.431 | 0.137 | air | 8 in the patent, asphere |
| 10 | -8.447 | 0.741 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | -6.29 | 0.753 | air | 10 in the patent, asphere |
| 12 | -5.708 | 0.322 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 19.002 | 0.791 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.616 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2007 | 3.6452E-04 | 4.6727E-06 | -3.5158E-05 | 4.0603E-05 | -3.108E-05 | 1.2527E-05 | -2.9275E-06 |
| 3 | -67.037 | -1.147E-03 | 1.0613E-03 | -2.4521E-04 | -2.9772E-05 | 4.9365E-05 | -2.0098E-05 | 4.3E-06 |
| 4 | -61.659 | -4.1711E-02 | 6.5523E-02 | -5.2302E-02 | 3.1195E-02 | -1.355E-02 | 4.081E-03 | -7.9699E-04 |
| 5 | 66.314 | -1.9078E-04 | 2.5165E-02 | -7.1973E-03 | -6.621E-03 | 1.0144E-02 | -6.222E-03 | 2.1138E-03 |
| 6 | 4.8161 | -5.0071E-02 | 2.8255E-02 | -8.6779E-03 | 4.1068E-03 | -2.921E-03 | 1.5086E-03 | -4.4799E-04 |
| 7 | 3.3871 | -4.0423E-02 | 2.582E-02 | -1.1249E-02 | 7.3533E-03 | -5.2567E-03 | 2.572E-03 | -7.5195E-04 |
| 8 | 9.8712 | -1.4726E-02 | 1.4871E-02 | -9.5031E-03 | -3.0599E-03 | 4.9474E-03 | -2.3086E-03 | 5.2615E-04 |
| 9 | 1.4554 | 8.9291E-03 | 1.3958E-02 | -2.5669E-02 | 1.1979E-02 | -1.8706E-03 | -4.1184E-04 | 2.0961E-04 |
| 10 | -0.52428 | 2.7703E-02 | -9.6647E-03 | -1.4328E-02 | 1.2622E-02 | -4.6286E-03 | 9.6001E-04 | -1.1812E-04 |
| 11 | 0.30619 | 1.3895E-02 | -1.2248E-02 | 1.9885E-03 | 5.5031E-04 | -2.9987E-04 | 5.9297E-05 | -6.1151E-06 |
| 12 | -1.1095 | -1.7244E-02 | -2.7075E-03 | 5.0039E-03 | -1.9096E-03 | 3.9946E-04 | -5.1943E-05 | 4.2203E-06 |
| 13 | -84.732 | -3.4388E-02 | 6.3713E-03 | 8.3623E-04 | -7.4837E-04 | 1.8954E-04 | -2.6784E-05 | 2.2596E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6729E-07 | -1.9327E-08 |
| 3 | -4.8184E-07 | 2.2012E-08 |
| 4 | 9.0027E-05 | -4.4419E-06 |
| 5 | -3.8528E-04 | 2.9444E-05 |
| 6 | 7.0563E-05 | -4.6187E-06 |
| 7 | 1.205E-04 | -8.1753E-06 |
| 8 | -5.894E-05 | 2.7206E-06 |
| 9 | -3.045E-05 | 1.57E-06 |
| 10 | 8.0703E-06 | -2.3571E-07 |
| 11 | 3.0344E-07 | -4.5989E-09 |
| 12 | -1.9782E-07 | 4.1054E-09 |
| 13 | -1.0659E-07 | 2.164E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.274 | mm | 0.0411 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.65 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
