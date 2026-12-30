# Miniature camera lens, 9 elements, 5.227 mm, f/1.9

- lens: US11803040B2/table-9
- source: US11803040B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.227
- f_number: 1.9
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.227 mm at f/1.9, with a
half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.459 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.995 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.995 | air | printed place of the stop |
| 2 | 42.448 | 0.536 | 1.64 / 23.54 | 1 in the patent, element 1, asphere |
| 3 | 5.875 | 0.129 | air | 2 in the patent, asphere |
| 4 | 2.369 | 0.689 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 53.893 | 0.149 | air | 4 in the patent, asphere |
| 6 | 2.405 | 0.354 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.08 | 0.413 | air | 6 in the patent, asphere |
| 8 | 5.844 | 0.388 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -27.41 | 0.138 | air | 8 in the patent, asphere |
| 10 | -8.454 | 0.22 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 13.937 | 0.208 | air | 10 in the patent, asphere |
| 12 | 11.294 | 0.58 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -11.465 | 0.103 | air | 12 in the patent, asphere |
| 14 | -5.865 | 0.23 | 1.64 / 23.54 | 13 in the patent, element 7, asphere |
| 15 | -14.91 | 0.142 | air | 14 in the patent, asphere |
| 16 | 2.531 | 0.577 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 4.572 | 0.749 | air | 16 in the patent, asphere |
| 18 | 15.763 | 0.864 | 1.5308 / 55.79 | 17 in the patent, element 9, asphere |
| 19 | 2.407 | 0.487 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.215 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -132.54 | -6.0626E-03 | -3.9189E-03 | 5.8893E-03 | -3.0014E-03 | 8.4216E-04 | -1.3105E-04 | 9.0483E-06 |
| 3 | -36.74 | -1.0841E-02 | -6.1447E-03 | 1.3685E-02 | -8.0035E-03 | 2.6031E-03 | -5.0216E-04 | 4.6213E-05 |
| 4 | -0.90522 | -1.6094E-02 | 2.5548E-03 | 3.3552E-03 | -1.361E-03 | 1.773E-04 | -2.3706E-05 | 6.133E-06 |
| 5 | 984.3 | -1.8777E-02 | 2.7677E-02 | -2.3396E-02 | 9.8857E-03 | -1.7101E-03 | 1.1609E-05 | -1.0524E-06 |
| 6 | -5.703 | -2.7255E-02 | 4.3504E-02 | -2.6703E-02 | 8.3913E-03 | -1.2736E-03 | 9.6029E-05 | -1.2664E-06 |
| 7 | -7.9649 | 3.3966E-02 | -2.0519E-02 | 2.2507E-02 | -1.2657E-02 | 2.973E-03 | -4.0462E-05 | -1.5781E-05 |
| 8 | -13.275 | -1.2179E-02 | -1.5063E-03 | 2.5399E-03 | -9.4711E-04 | 5.1145E-05 | -1.1594E-04 | 4.0118E-05 |
| 9 | -73.177 | 2.4041E-03 | -9.5426E-04 | -2.6347E-04 | 3.1161E-05 | 3.0587E-05 | -8.1224E-06 | -5.3294E-06 |
| 10 | -8.5518 | 2.9528E-03 | 7.7807E-04 | 2.3223E-05 | -8.5703E-05 | -1.803E-05 | 2.4917E-05 | 1.2473E-05 |
| 11 | -271.06 | -3.306E-03 | -7.5682E-03 | 4.4272E-04 | 3.1168E-04 | -1.3576E-04 | -1.7182E-05 | 1.0846E-05 |
| 12 | 16.439 | -9.1604E-03 | -5.2481E-03 | 2.6317E-05 | -6.7251E-04 | -1.3654E-04 | 3.4223E-05 | 1.8372E-05 |
| 13 | 35.957 | -5.439E-02 | 2.1133E-02 | -6.4867E-03 | -2.8022E-03 | 2.6437E-03 | -7.5608E-04 | 8.6692E-05 |
| 14 | 7.8635 | -1.4788E-02 | 2.5944E-02 | -1.9942E-02 | 8.2497E-03 | -1.5222E-03 | 9.2182E-05 | 7.9275E-07 |
| 15 | -396.71 | -2.4341E-02 | 1.7589E-02 | -7.5374E-03 | 2.487E-03 | -4.7395E-04 | 3.6728E-05 | -1.8222E-07 |
| 16 | -4.3846 | -1.0329E-02 | -4.5234E-03 | -5.158E-04 | 9.118E-05 | -8.2625E-06 | 4.5223E-06 | -2.5506E-07 |
| 17 | -5.503 | 1.8352E-02 | -1.3473E-02 | 2.1916E-03 | -1.6154E-04 | 7.7244E-06 | -4.6023E-07 | 1.713E-08 |
| 18 | 6.7968 | -8.4039E-02 | 1.7069E-02 | -1.1528E-03 | -3.4418E-05 | 9.2898E-06 | -4.8217E-07 | 8.3429E-09 |
| 19 | -1.1163 | -8.0433E-02 | 2.0544E-02 | -3.9451E-03 | 4.886E-04 | -3.6218E-05 | 1.448E-06 | -2.3839E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.2898E-08 | -2.2312E-08 |
| 3 | 1.4991E-06 | -6.0497E-07 |
| 4 | 8.6635E-06 | -3.1118E-06 |
| 5 | 5.1046E-06 | -1.1506E-07 |
| 6 | -7.4148E-06 | 1.4314E-07 |
| 7 | -1.5947E-06 | -4.2353E-06 |
| 8 | 2.2776E-06 | 3.0754E-06 |
| 9 | -1.706E-06 | 1.0066E-06 |
| 10 | 6.7127E-07 | -3.8356E-06 |
| 11 | -1.5331E-06 | -6.6342E-07 |
| 12 | 1.1332E-07 | 1.3838E-07 |
| 13 | 4.577E-07 | 4.2369E-08 |
| 14 | -1.7964E-07 | -3.5027E-08 |
| 15 | 3.0921E-10 | -3.2605E-09 |
| 16 | -1.1532E-09 | -7.2952E-10 |
| 17 | 2.6487E-11 | 4.1079E-12 |
| 18 | -2.4131E-12 | -5.2125E-13 |
| 19 | -2.906E-14 | 8.5744E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.227 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.305 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.459 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.995 leads there.
