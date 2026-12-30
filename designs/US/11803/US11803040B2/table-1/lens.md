# Miniature camera lens, 9 elements, 5.229 mm, f/1.9

- lens: US11803040B2/table-1
- source: US11803040B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.229
- f_number: 1.9
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.229 mm at f/1.9, with a
half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.733 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.061 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.061 | air | printed place of the stop |
| 2 | 6.599 | 0.328 | 1.64 / 23.54 | 1 in the patent, element 1, asphere |
| 3 | 4.775 | 0.434 | air | 2 in the patent, asphere |
| 4 | 2.572 | 0.758 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 2834.115 | 0.109 | air | 4 in the patent, asphere |
| 6 | 3.014 | 0.247 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.267 | 0.418 | air | 6 in the patent, asphere |
| 8 | 9.343 | 0.394 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -10.369 | 0.08 | air | 8 in the patent, asphere |
| 10 | -7.79 | 0.22 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 10.863 | 0.197 | air | 10 in the patent, asphere |
| 12 | 11.42 | 0.437 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -11.933 | 0.145 | air | 12 in the patent, asphere |
| 14 | -6.098 | 0.22 | 1.64 / 23.54 | 13 in the patent, element 7, asphere |
| 15 | -15.883 | 0.166 | air | 14 in the patent, asphere |
| 16 | 2.532 | 0.608 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 4.541 | 0.733 | air | 16 in the patent, asphere |
| 18 | 12.94 | 0.891 | 1.5308 / 55.79 | 17 in the patent, element 9, asphere |
| 19 | 2.344 | 0.487 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.207 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.45 | -5.6286E-03 | -3.7248E-03 | 5.934E-03 | -3.0245E-03 | 8.4115E-04 | -1.3077E-04 | 8.9923E-06 |
| 3 | -11.912 | -6.7226E-03 | -6.2712E-03 | 1.299E-02 | -7.9238E-03 | 2.6682E-03 | -4.9819E-04 | 4.081E-05 |
| 4 | -0.24726 | -7.9113E-03 | -8.3999E-04 | 2.8432E-03 | -1.1917E-03 | 2.8298E-04 | -5.1942E-06 | -5.3328E-06 |
| 5 | -643.57 | -3.6132E-02 | 3.5403E-02 | -2.3555E-02 | 9.4779E-03 | -1.7223E-03 | 4.8924E-05 | 2.096E-06 |
| 6 | -9.3197 | -4.1429E-02 | 4.4951E-02 | -2.5108E-02 | 8.1652E-03 | -1.4702E-03 | 5.2308E-05 | -3.6475E-07 |
| 7 | -9.6064 | 3.3599E-02 | -2.3202E-02 | 2.3432E-02 | -1.2137E-02 | 2.8574E-03 | -1.4161E-04 | -4.3377E-05 |
| 8 | -19.501 | -1.2615E-02 | -1.051E-03 | 3.2295E-03 | -7.6921E-04 | 8.8586E-05 | -1.0115E-04 | 4.7905E-05 |
| 9 | -20.685 | 1.4429E-03 | -4.5772E-04 | 1.1348E-04 | 1.5913E-04 | 4.1359E-05 | -8.3518E-06 | -9.1167E-06 |
| 10 | -8.7007 | 2.5057E-03 | 7.1252E-04 | 2.6375E-05 | -4.9511E-05 | -5.1693E-06 | 1.4652E-05 | 7.5468E-06 |
| 11 | -198.61 | -1.8818E-03 | -7.9534E-03 | 3.7807E-04 | 2.9147E-04 | -1.4247E-04 | -2.0028E-05 | 1.1287E-05 |
| 12 | 9.9518 | -1.0864E-02 | -3.5968E-03 | 8.0131E-05 | -7.2492E-04 | -1.5445E-04 | 3.0295E-05 | 1.8437E-05 |
| 13 | 27.512 | -4.194E-02 | 2.0824E-02 | -6.6828E-03 | -2.8329E-03 | 2.6407E-03 | -7.5626E-04 | 8.6654E-05 |
| 14 | 4.6276 | -1.0186E-02 | 2.6537E-02 | -2.0488E-02 | 8.186E-03 | -1.5288E-03 | 9.1584E-05 | 8.1963E-07 |
| 15 | -266.66 | -2.7895E-02 | 1.7744E-02 | -7.5218E-03 | 2.4873E-03 | -4.7424E-04 | 3.6621E-05 | -1.9551E-07 |
| 16 | -4.8059 | -9.9754E-03 | -4.6352E-03 | -5.4993E-04 | 8.5835E-05 | -8.7309E-06 | 4.4936E-06 | -2.5331E-07 |
| 17 | -6.4522 | 1.8857E-02 | -1.337E-02 | 2.1944E-03 | -1.6181E-04 | 7.6752E-06 | -4.634E-07 | 1.6893E-08 |
| 18 | 5.2019 | -8.4214E-02 | 1.7055E-02 | -1.1538E-03 | -3.4504E-05 | 9.2845E-06 | -4.824E-07 | 8.3405E-09 |
| 19 | -1.1168 | -8.0358E-02 | 2.0549E-02 | -3.9457E-03 | 4.8857E-04 | -3.6218E-05 | 1.448E-06 | -2.3838E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.2222E-09 | -1.7712E-08 |
| 3 | -1.5289E-07 | -1.113E-07 |
| 4 | 1.6707E-06 | -1.1539E-06 |
| 5 | -6.5612E-08 | 5.95E-07 |
| 6 | -2.3715E-06 | 1.8932E-06 |
| 7 | -4.2606E-07 | 9.4985E-07 |
| 8 | -2.0331E-06 | -3.0565E-06 |
| 9 | -2.4177E-06 | 8.3682E-07 |
| 10 | 9.4741E-07 | -1.4482E-06 |
| 11 | -4.7768E-07 | 1.025E-08 |
| 12 | 3.6387E-07 | 2.3503E-07 |
| 13 | 4.0495E-07 | 8.6692E-08 |
| 14 | -8.4063E-08 | -7.0669E-10 |
| 15 | -2.0203E-10 | -1.3526E-09 |
| 16 | 1.1455E-09 | -1.7601E-10 |
| 17 | 2.4953E-12 | 1.2914E-12 |
| 18 | -6.1472E-13 | -1.6856E-13 |
| 19 | 2.0043E-14 | 1.348E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.229 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.3 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.733 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.061 leads there.
