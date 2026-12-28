# Miniature camera lens, 9 elements, 5.45 mm, f/1.9

- lens: US11947189B2/table-5
- source: US11947189B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 1.9
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.45 mm at f/1.9, with a half
field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.252 | air | stop in the patent, stop |
| 2 | 4.386 | 0.315 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.012 | 0.102 | air | 2 in the patent, asphere |
| 4 | 1.669 | 0.565 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 5.903 | 0.149 | air | 4 in the patent, asphere |
| 6 | 5.034 | 0.507 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.832 | 0.136 | air | 6 in the patent, asphere |
| 8 | 4.985 | 0.608 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -110.713 | 0.39 | air | 8 in the patent, asphere |
| 10 | 27.725 | 0.497 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -136.29 | 0.06 | air | 10 in the patent, asphere |
| 12 | 3.771 | 0.319 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 4.15 | 0.31 | air | 12 in the patent, asphere |
| 14 | -3.36 | 0.22 | 1.64 / 23.54 | 13 in the patent, element 7, asphere |
| 15 | -3.887 | 0.055 | air | 14 in the patent, asphere |
| 16 | 2.663 | 0.949 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 5.217 | 0.807 | air | 16 in the patent, asphere |
| 18 | 9.97 | 0.499 | 1.5346 / 55.69 | 17 in the patent, element 9, asphere |
| 19 | 2.425 | 0.634 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.246 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6681 | -1.1564E-02 | 8.0496E-03 | 3.8284E-03 | -2.0391E-03 | 4.8696E-04 | -4.5804E-05 | 9.0782E-06 |
| 3 | -9.4903 | -3.2095E-02 | 1.7521E-02 | 5.362E-03 | -9.5843E-04 | -5.9348E-04 | 1.9581E-05 | 9.9083E-05 |
| 4 | -4.5063 | -2.5547E-02 | 1.3284E-02 | -2.2554E-03 | -7.3932E-04 | 8.5762E-05 | 1.3788E-04 | -9.2864E-05 |
| 5 | -45.971 | -3.2794E-02 | 4.1481E-02 | -3.1996E-02 | 1.1006E-02 | -1.4176E-03 | -2.531E-05 | -4.0152E-05 |
| 6 | -92.041 | -5.2908E-02 | 5.2266E-02 | -3.0379E-02 | 8.5406E-03 | -1.6642E-03 | 6.5791E-04 | -1.4599E-04 |
| 7 | -29.434 | 7.0705E-03 | -1.4616E-02 | 2.3992E-02 | -1.6379E-02 | 4.1577E-03 | 4.0176E-05 | -1.1394E-04 |
| 8 | -75.94 | -7.4546E-04 | -1.7893E-03 | 8.15E-03 | -4.0157E-03 | -2.0106E-04 | 6.116E-04 | -1.1552E-04 |
| 9 | 1000 | -1.7682E-02 | 5.8386E-03 | -6.5565E-03 | 1.6369E-03 | 2.3358E-04 | -1.7204E-04 | 1.9487E-05 |
| 10 | 247.59 | -5.2003E-03 | -4.3619E-04 | 1.0112E-03 | -1.7041E-03 | -5.0549E-05 | 1.6316E-04 | -2.7665E-05 |
| 11 | 1000 | -4.041E-02 | 5.4682E-03 | -1.0858E-03 | -3.8392E-04 | -4.2324E-05 | 1.9551E-05 | 5.0524E-06 |
| 12 | -69.479 | -4.1343E-03 | -1.7481E-02 | 1.0009E-04 | 4.3604E-04 | -5.6898E-06 | 2.8739E-05 | -3.3899E-06 |
| 13 | -110.47 | -4.2016E-02 | 1.6246E-02 | -8.1477E-03 | -3.1703E-03 | 3.643E-03 | -1.0463E-03 | 1.0229E-04 |
| 14 | 0.34487 | -2.3702E-03 | 3.0429E-02 | -2.4868E-02 | 1.0338E-02 | -1.9969E-03 | 1.3207E-04 | 1.9673E-06 |
| 15 | -20.685 | -3.3054E-02 | 3.1539E-02 | -1.7682E-02 | 5.7727E-03 | -9.1728E-04 | 5.9724E-05 | -7.2411E-07 |
| 16 | -8.7809 | -2.8046E-02 | 8.4517E-03 | -5.5249E-03 | 1.3334E-03 | -1.9882E-04 | 1.5867E-05 | 1.0226E-07 |
| 17 | -11.573 | -1.0776E-02 | 3.1764E-03 | -1.4961E-03 | 2.8049E-04 | -2.1174E-05 | 3.955E-07 | 1.2275E-08 |
| 18 | 2.7087 | -9.755E-02 | 2.4538E-02 | -3.4657E-03 | 3.5161E-04 | -2.6147E-05 | 1.2118E-06 | -2.4773E-08 |
| 19 | -3.6422 | -7.0921E-02 | 2.0949E-02 | -4.3774E-03 | 5.9345E-04 | -4.8331E-05 | 2.1255E-06 | -3.8506E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.3 deg | 4.35 | mm | 0.087 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
