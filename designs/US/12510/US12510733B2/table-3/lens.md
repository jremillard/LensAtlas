# Miniature camera lens, 7 elements, 6.282 mm

- lens: US12510733B2/table-3
- source: US12510733B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.282
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.282 mm, with a half field
of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.301 | 0.915 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.349 | 0.112 | air | asphere |
| 3 | 11.320 | 0.23 | 1.680 / 18.4 | element 2, asphere |
| 4 | 5.623 | 0.352 | air | asphere |
| 5 | 25.682 | 0.357 | 1.544 / 56.1 | element 3, asphere |
| 6 | -54.803 | 0.241 | air | asphere |
| 7 | -30.310 | 0.329 | 1.680 / 18.4 | element 4, asphere |
| 8 | 445.299 | 0.45 | air | asphere |
| 9 | 19.205 | 0.3 | 1.614 / 25.9 | element 5, asphere |
| 10 | 9.643 | 0.508 | air | asphere |
| 11 | 4.128 | 0.671 | 1.567 / 38.0 | element 6, asphere |
| 12 | 29.355 | 1.099 | air | asphere |
| 13 | 7.167 | 0.45 | 1.535 / 56.1 | element 7, asphere |
| 14 | 2.079 | 0.249 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.696 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.426363 | -1.5346E-02 | 8.4936E-02 | -1.84601E-01 | 1.9314E-01 | 2.1031E-02 | -3.50485E-01 | 5.2405E-01 | -4.40647E-01 | 2.42896E-01 | -9.117E-02 | 2.3189E-02 | -3.835E-03 | 3.73E-04 | -1.6E-05 |
| 2 | 9.800324 | -2.6028E-02 | 2.17915E-01 | -1.049121E+00 | 3.104755E+00 | -6.089102E+00 | 8.301154E+00 | -8.089381E+00 | 5.714169E+00 | -2.932324E+00 | 1.08222E+00 | -2.79845E-01 | 4.8114E-02 | -4.939E-03 | 2.29E-04 |
| 3 | 45.13576 | 8.445E-03 | -7.7869E-02 | 3.73837E-01 | -1.197886E+00 | 2.726011E+00 | -4.461914E+00 | 5.289808E+00 | -4.556641E+00 | 2.843588E+00 | -1.269938E+00 | 3.95131E-01 | -8.1284E-02 | 9.932E-03 | -5.46E-04 |
| 4 | 2.641703 | 1.972E-03 | 4.8586E-02 | -4.89241E-01 | 2.554206E+00 | -8.143755E+00 | 1.7329687E+01 | -2.572727E+01 | 2.7232755E+01 | -2.068183E+01 | 1.1180802E+01 | -4.197133E+00 | 1.038988E+00 | -1.52377E-01 | 1.0018E-02 |
| 5 | 0 | -4.5548E-02 | 3.6106E-01 | -2.394824E+00 | 1.0148808E+01 | -2.9100398E+01 | 5.8471105E+01 | -8.4081211E+01 | 8.7437595E+01 | -6.578209E+01 | 3.5414679E+01 | -1.3287499E+01 | 3.297067E+00 | -4.8592E-01 | 3.2185E-02 |
| 6 | -99 | -2.5161E-02 | 4.1954E-02 | -2.02667E-01 | 5.46377E-01 | -7.93469E-01 | 3.67837E-01 | 7.87774E-01 | -1.800374E+00 | 1.869682E+00 | -1.198046E+00 | 4.99712E-01 | -1.3319E-01 | 2.0756E-02 | -1.449E-03 |
| 7 | 0 | -2.1877E-02 | -1.07268E-01 | 1.17745E-01 | 1.465137E+00 | -8.514406E+00 | 2.3640103E+01 | -4.11684E+01 | 4.8673221E+01 | -4.021007E+01 | 2.3283791E+01 | -9.274675E+00 | 2.422448E+00 | -3.7363E-01 | 2.5794E-02 |
| 8 | 0 | -3.176E-02 | -1.16406E-01 | 8.29823E-01 | -3.010154E+00 | 6.843879E+00 | -1.058691E+01 | 1.1586786E+01 | -9.141327E+00 | 5.222478E+00 | -2.141581E+00 | 6.14551E-01 | -1.1717E-01 | 1.3334E-02 | -6.85E-04 |
| 9 | 0 | -8.791E-02 | -2.6464E-02 | 4.27903E-01 | -1.275172E+00 | 2.236854E+00 | -2.621943E+00 | 2.14826E+00 | -1.255822E+00 | 5.26563E-01 | -1.57015E-01 | 3.246E-02 | -4.415E-03 | 3.55E-04 | -1.3E-05 |
| 10 | -50.21475 | -1.19725E-01 | 9.8301E-02 | -9.5836E-02 | 9.1632E-02 | -7.2671E-02 | 4.4413E-02 | -2.0623E-02 | 7.271E-03 | -1.943E-03 | 3.9E-04 | -5.7E-05 | 6E-06 | 0 | 0 |
| 11 | -16.521132 | -1.5402E-02 | 1.162E-02 | -2.4666E-02 | 2.2683E-02 | -1.3103E-02 | 5.14E-03 | -1.409E-03 | 2.71E-04 | -3.6E-05 | 3E-06 | 0 | 0 | 0 | 0 |
| 12 | 11.126544 | -2.589E-03 | 8.933E-03 | -1.8538E-02 | 1.4807E-02 | -7.515E-03 | 2.673E-03 | -6.89E-04 | 1.3E-04 | -1.8E-05 | 2E-06 | 0 | 0 | 0 | 0 |
| 13 | 1.114274 | -1.423E-01 | 6.2598E-02 | -2.4268E-02 | 7.346E-03 | -1.601E-03 | 2.51E-04 | -2.9E-05 | 2E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -7.79279 | -6.7131E-02 | 2.8268E-02 | -1.027E-02 | 2.9E-03 | -6.3E-04 | 1.05E-04 | -1.4E-05 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.282 | mm | 0.0251 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
