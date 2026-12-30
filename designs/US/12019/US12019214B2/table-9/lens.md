# Miniature camera lens, 8 elements, 9 mm, f/1.91

- lens: US12019214B2/table-9
- source: US12019214B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 1.91
- half_field_deg: 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 9 mm at f/1.91, with a half
field of 23.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.997 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 23.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.103 | 0.943 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 5.015 | 0.077 | air | asphere |
| 3 | 4.055 | 0.3 | 1.6800 / 18.40 | element 2, asphere |
| 4 | 2.897 | 0.072 | air | asphere |
| 5 | 4.320 | 0.927 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 16.450 | 0.119 | air | asphere |
| 7 | 3.582 | 0.32 | 1.6800 / 18.40 | element 4, asphere |
| 8 | 3.903 | 0.788 | air | asphere |
| 9 | 8.324 | 0.38 | 1.6800 / 18.40 | element 5, asphere |
| 10 | 6.851 | 1.025 | air | asphere |
| 11 | -43.419 | 0.5 | 1.6800 / 18.40 | element 6, asphere |
| 12 | -21.624 | 0.556 | air | asphere |
| 13 | 6.513 | 0.5 | 1.5444 / 55.82 | element 7, asphere |
| 14 | 4.241 | 1.097 | air | asphere |
| 15 | -8.062 | 0.534 | 1.5444 / 55.82 | element 8, asphere |
| 16 | 111.320 | 0.4 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 18 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.26166 | 6.4978E-04 | -7.9801E-04 | 1.3781E-03 | -9.8088E-04 | 3.68E-04 | -7.9956E-05 | 9.7428E-06 | -5.8629E-07 | 1.2165E-08 |
| 2 | 2.8908 | -2.9248E-02 | 4.1125E-03 | 3.5645E-02 | -4.3726E-02 | 2.4679E-02 | -7.8657E-03 | 1.4498E-03 | -1.4404E-04 | 5.965E-06 |
| 3 | -9.9821 | -2.7764E-02 | -8.1936E-03 | 4.9389E-02 | -5.0012E-02 | 2.6338E-02 | -8.1321E-03 | 1.4768E-03 | -1.4589E-04 | 6.0411E-06 |
| 4 | -7.7554 | 4.1471E-02 | -2.4959E-02 | -5.0893E-02 | 8.173E-02 | -5.0199E-02 | 1.6525E-02 | -3.0753E-03 | 3.0518E-04 | -1.257E-05 |
| 5 | 2.4929 | 5.1634E-02 | -2.1223E-02 | -8.0236E-02 | 1.1348E-01 | -6.8032E-02 | 2.2375E-02 | -4.2049E-03 | 4.2458E-04 | -1.7925E-05 |
| 6 | 9.1913 | 1.8768E-03 | 7.2859E-03 | -1.6534E-02 | 2.0079E-02 | -1.2958E-02 | 4.6877E-03 | -9.5556E-04 | 1.0221E-04 | -4.4538E-06 |
| 7 | -14.725 | -8.0505E-03 | -4.7749E-03 | 4.9622E-04 | 6.9263E-03 | -6.9916E-03 | 3.1122E-03 | -7.3147E-04 | 8.8144E-05 | -4.2776E-06 |
| 8 | -12.781 | -2.0542E-02 | 2.6374E-05 | 5.4611E-03 | -3.0726E-03 | 4.3198E-04 | 1.8036E-04 | -8.8318E-05 | 1.4525E-05 | -8.5803E-07 |
| 9 | -6.0929 | -2.504E-02 | 5.6243E-03 | 2.0623E-03 | -1.559E-03 | 4.2451E-04 | -1.0448E-04 | 1.96E-05 | -1.7269E-06 | 0 |
| 10 | -0.25173 | -2.6022E-02 | 5.8224E-03 | 1.1348E-03 | -1.1681E-03 | 4.4852E-04 | -1.9802E-04 | 5.9746E-05 | -9.3624E-06 | 5.8751E-07 |
| 11 | 8.5895 | -1.6634E-02 | -2.2539E-03 | -2.9364E-03 | 5.9107E-03 | -5.4343E-03 | 2.7532E-03 | -8.0554E-04 | 1.2378E-04 | -7.5727E-06 |
| 12 | 9.6786 | -1.803E-02 | -1.0347E-03 | 2.6087E-03 | -1.3668E-03 | 1.6331E-04 | 1.291E-04 | -6.7057E-05 | 1.2444E-05 | -8.0947E-07 |
| 13 | -5.7478 | -6.4897E-02 | -1.4771E-03 | 6.0941E-03 | -1.2217E-03 | -1.1362E-03 | 8.0985E-04 | -2.2798E-04 | 3.0565E-05 | -1.59E-06 |
| 14 | -7.5718 | -4.5939E-02 | -3.5813E-03 | 8.198E-03 | -4.3182E-03 | 1.2922E-03 | -2.3771E-04 | 2.6394E-05 | -1.609E-06 | 4.1159E-08 |
| 15 | 0.46612 | -1.4398E-02 | -4.528E-03 | 3.998E-03 | -1.3079E-03 | 2.5172E-04 | -2.9806E-05 | 2.1102E-06 | -8.1415E-08 | 1.3122E-09 |
| 16 | -10.969 | -2.3373E-02 | -1.1671E-03 | 2.1189E-03 | -6.3037E-04 | 1.0666E-04 | -1.1638E-05 | 8.1203E-07 | -3.3095E-08 | 5.9924E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.0846 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 10 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Field: the patent also prints the image height 4 mm.
