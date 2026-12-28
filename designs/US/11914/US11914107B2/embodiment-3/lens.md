# Miniature camera lens, 9 elements, 6.734 mm, f/1.7

- lens: US11914107B2/embodiment-3
- source: US11914107B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.734
- f_number: 1.7
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 6.734 mm at f/1.7, with a
half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.769 | air | stop in the patent, stop |
| 2 | 2.954 | 0.728 | 1.5444 / 56.43 | 1 in the patent, element 1, asphere |
| 3 | 3.607 | 0.054 | air | 2 in the patent, asphere |
| 4 | 3.764 | 0.426 | 1.5444 / 56.43 | 3 in the patent, element 2, asphere |
| 5 | 10.975 | 0.208 | air | 4 in the patent, asphere |
| 6 | 5.979 | 0.3 | 1.68 / 18.4 | 5 in the patent, element 3, asphere |
| 7 | 4.114 | 0.581 | air | 6 in the patent, asphere |
| 8 | 17.923 | 0.546 | 1.5444 / 56.43 | 7 in the patent, element 4, asphere |
| 9 | 44.09 | 0.354 | air | 8 in the patent, asphere |
| 10 | 37.775 | 0.401 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -9.401 | 0.162 | air | 10 in the patent, asphere |
| 12 | -4.784 | 0.38 | 1.6023 / 28.29 | 11 in the patent, element 6, asphere |
| 13 | -19.749 | 0.306 | air | 12 in the patent, asphere |
| 14 | -15.448 | 0.4 | 1.68 / 18.4 | 13 in the patent, element 7, asphere |
| 15 | -13.266 | 0.055 | air | 14 in the patent, asphere |
| 16 | 3.644 | 0.666 | 1.5444 / 56.43 | 15 in the patent, element 8, asphere |
| 17 | 67.134 | 1.413 | air | 16 in the patent, asphere |
| 18 | -7.388 | 0.632 | 1.5444 / 56.43 | 17 in the patent, element 9, asphere |
| 19 | 4.188 | 0.5 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.178 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.068168 | -7.4225E-04 | 4.303E-04 | -1.1083E-04 | 3.9696E-05 | -6.5848E-06 | 0 | 0 |
| 3 | -6.6345 | -3.4748E-03 | 4.0273E-04 | -3.4436E-03 | 1.8092E-03 | -3.8413E-04 | 4.3798E-05 | -2.5662E-06 |
| 4 | -9.932 | 4.0479E-03 | -2.2256E-03 | -2.0304E-03 | 1.2826E-03 | -2.2126E-04 | 1.6254E-05 | 0 |
| 5 | 1.5892 | -5.411E-03 | 5.7995E-03 | -2.1272E-03 | 5.3359E-04 | -7.2779E-05 | 3.4186E-06 | 1.5286E-06 |
| 6 | -3.6743 | -2.4707E-02 | 9.3509E-03 | -2.5808E-03 | 9.8048E-05 | 1.1959E-04 | -1.7655E-05 | 0 |
| 7 | 1.6306 | -2.4506E-02 | 6.8074E-03 | -1.4014E-03 | -1.5935E-04 | 1.6149E-04 | -1.7629E-05 | 0 |
| 8 | 5.0546 | -1.0075E-02 | 1.3918E-03 | -1.5379E-03 | 5.4772E-04 | -1.9026E-04 | 2.9805E-05 | -6.1868E-08 |
| 9 | -1.9588 | -1.7963E-02 | 4.6487E-03 | -4.6593E-03 | 2.4545E-03 | -8.3464E-04 | 1.3292E-04 | -6.844E-06 |
| 10 | -5.7445 | -2.2091E-02 | -1.581E-02 | 1.6525E-02 | -1.4873E-02 | 7.6071E-03 | -2.1298E-03 | 3.0823E-04 |
| 11 | 8.2475 | 1.3463E-02 | -4.8855E-02 | 3.2377E-02 | -1.5867E-02 | 5.6437E-03 | -1.2341E-03 | 1.4365E-04 |
| 12 | 0.1727 | 2.3619E-02 | -5.6498E-02 | 4.6895E-02 | -2.1021E-02 | 5.9658E-03 | -1.1003E-03 | 1.2742E-04 |
| 13 | 9.7603 | -1.6144E-02 | -2.9166E-02 | 3.077E-02 | -1.3962E-02 | 3.5261E-03 | -5.21E-04 | 4.4586E-05 |
| 14 | 9.3875 | 1.5682E-02 | -1.4966E-02 | 7.7967E-03 | -2.7219E-03 | 6.1374E-04 | -9.4187E-05 | 9.6219E-06 |
| 15 | 9.7757 | 1.0177E-02 | -1.96E-03 | -1.7112E-03 | 1.0613E-03 | -2.9542E-04 | 4.6102E-05 | -4.1192E-06 |
| 16 | -0.63675 | -1.115E-02 | -6.6244E-04 | 3.5976E-04 | -6.0877E-05 | 3.9294E-06 | -2.0509E-08 | -8.778E-09 |
| 17 | -3.0187 | 1.4776E-02 | -5.7684E-03 | 1.3812E-03 | -2.1263E-04 | 1.9963E-05 | -1.1372E-06 | 3.8419E-08 |
| 18 | -9.939 | -3.2206E-02 | 4.3727E-03 | -1.4941E-04 | -1.5901E-05 | 2.1992E-06 | -1.2603E-07 | 4.0496E-09 |
| 19 | -0.8515 | -3.288E-02 | 5.7796E-03 | -7.8871E-04 | 7.8468E-05 | -5.4092E-06 | 2.4522E-07 | -6.9224E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.7884E-05 | 0 |
| 11 | -6.747E-06 | 0 |
| 12 | -8.3856E-06 | 2.3747E-07 |
| 13 | -2.0374E-06 | 3.8112E-08 |
| 14 | -5.7225E-07 | 1.4522E-08 |
| 15 | 1.9741E-07 | -3.9443E-09 |
| 16 | 3.7967E-10 | -5.0077E-12 |
| 17 | -7.0707E-10 | 5.4422E-12 |
| 18 | -7.1103E-11 | 5.3126E-13 |
| 19 | 1.1001E-10 | -7.5007E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.734 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.0 deg | 6 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
