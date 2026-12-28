# Miniature camera lens, 8 elements, 4.56 mm, f/1.55

- lens: US10571661B2/embodiment-5
- source: US10571661B2
- example: Embodiment 5, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 1.55
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 4.56 mm at f/1.55, with a half field of 39.2 degrees.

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
| 1 | infinity | -0.387 | air | stop |
| 2 | 2.264 | 0.642 | 1.535 / 55.8 | element 1, asphere |
| 3 | 4.221 | 0.048 | air | asphere |
| 4 | 3.153 | 0.202 | 1.671 / 19.5 | element 2, asphere |
| 5 | 2.345 | 0.208 | air | asphere |
| 6 | 2.44 | 0.488 | 1.544 / 56 | element 3, asphere |
| 7 | 6.044 | 0.073 | air | asphere |
| 8 | infinity | 0.42 | air |  |
| 9 | 528.763 | 0.272 | 1.671 / 19.5 | element 4, asphere |
| 10 | 12.347 | 0.172 | air | asphere |
| 11 | -5.075 | 0.526 | 1.544 / 56 | element 5, asphere |
| 12 | -1.891 | 0.069 | air | asphere |
| 13 | 5.629 | 0.379 | 1.671 / 19.5 | element 6, asphere |
| 14 | 3.729 | 0.634 | air | asphere |
| 15 | 1.646 | 0.378 | 1.53 / 55.8 | element 7, asphere |
| 16 | 1.105 | 0.387 | air | asphere |
| 17 | -59.623 | 0.442 | 1.639 / 23.3 | element 8, asphere |
| 18 | -89.336 | 0.299 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.113 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17992 | -2.3168E-03 | 2.0819E-03 | -8.8122E-03 | 6.1312E-03 | -3.0725E-03 | 4.2969E-04 | 0 |
| 3 | -0.87259 | -2.9017E-02 | -3.0175E-02 | 2.2261E-02 | -7.2593E-03 | 6.4481E-04 | 0 | 0 |
| 4 | -26.564 | 1.1658E-02 | -7.5949E-02 | 8.7431E-02 | -4.3674E-02 | 1.2358E-02 | -1.6039E-03 | 0 |
| 5 | -12.345 | 5.5408E-03 | -3.877E-02 | 5.0172E-02 | -1.8363E-02 | 8.6512E-04 | 8.9868E-04 | 0 |
| 6 | -9.2403 | 3.1431E-02 | -5.2698E-02 | 2.6249E-02 | -9.2839E-03 | 3.8706E-04 | 7.4904E-04 | 0 |
| 7 | 6.9357 | -9.7482E-03 | -1.9227E-02 | -5.5651E-03 | 5.9304E-03 | -2.1474E-03 | 1.7616E-04 | 0 |
| 9 | -21.585 | -1.2489E-01 | 1.5744E-01 | -3.1779E-01 | 3.0813E-01 | -1.4703E-01 | 3.2643E-02 | -2.5225E-03 |
| 10 | 53.417 | -1.9848E-01 | 3.8749E-01 | -5.8212E-01 | 4.5895E-01 | -1.9323E-01 | 4.076E-02 | -3.3385E-03 |
| 11 | 9.3168 | -1.6309E-01 | 5.3201E-01 | -6.7838E-01 | 4.66E-01 | -1.7727E-01 | 3.3965E-02 | -2.1823E-03 |
| 12 | -1.4348 | 7.1684E-02 | -8.781E-02 | 8.0966E-02 | -4.454E-02 | 1.3155E-02 | -1.8009E-03 | 7.8936E-05 |
| 13 | 1.5297 | 1.3332E-01 | -2.5453E-01 | 2.1012E-01 | -1.195E-01 | 4.5363E-02 | -1.1179E-02 | 1.6143E-03 |
| 14 | -9.7262 | 4.3111E-02 | -8.0934E-02 | 4.2532E-02 | -1.4166E-02 | 2.8939E-03 | -3.1529E-04 | 1.3849E-05 |
| 15 | -6.3267 | -1.8181E-01 | 9.4869E-02 | -5.7436E-02 | 2.6763E-02 | -7.6649E-03 | 1.3306E-03 | -1.3776E-04 |
| 16 | -4.4864 | -1.2114E-01 | 5.7826E-02 | -2.233E-02 | 5.8772E-03 | -9.4439E-04 | 8.575E-05 | -3.7276E-06 |
| 17 | 90 | -5.9752E-02 | 6.7728E-02 | -3.5115E-02 | 1.0019E-02 | -1.7284E-03 | 1.8564E-04 | -1.2162E-05 |
| 18 | -90 | -2.7501E-02 | 3.2251E-02 | -1.4585E-02 | 3.4594E-03 | -4.9123E-04 | 4.3627E-05 | -2.3901E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 2.7057E-07 | 0 |
| 11 | -9.0546E-05 | 0 |
| 12 | 0 | 0 |
| 13 | -1.0128E-04 | 0 |
| 14 | 0 | 0 |
| 15 | 7.8482E-06 | -1.8964E-07 |
| 16 | 2.6386E-08 | 2.1119E-09 |
| 17 | 4.4548E-07 | -7.0015E-09 |
| 18 | 7.4254E-08 | -1.0048E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.19 | mm | 0.0655 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.15 | mm | 0.121 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.18 | mm | 0.0574 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.85 | mm | 0.151 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -17.91 | mm | 0.143 | printed | TABLE-US-00020 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.36 | mm | 0.0669 | printed | TABLE-US-00020 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -282.3 | mm | 2.26 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
