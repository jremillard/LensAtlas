# Miniature camera lens, 8 elements, 8.132 mm, f/2.4

- lens: US12032128B2/embodiment-1
- source: US12032128B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.132
- f_number: 2.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 8.132 mm at f/2.4, with a half field of
20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop in the patent, stop |
| 2 | 2.887 | 0.835 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 26.932 | 0.05 | air | 2 in the patent, asphere |
| 4 | 6.099 | 0.337 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 7.534 | 0.385 | air | 4 in the patent, asphere |
| 6 | 19.678 | 0.492 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -8.35 | 0.179 | air | 6 in the patent, asphere |
| 8 | -3.002 | 0.3 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 11.532 | 0.624 | air | 8 in the patent, asphere |
| 10 | 3.578 | 0.363 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 5.562 | 1.438 | air | 10 in the patent, asphere |
| 12 | -8.49 | 0.304 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -5.269 | 0.062 | air | 12 in the patent, asphere |
| 14 | -8.859 | 1.093 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -4.484 | 0.33 | air | 14 in the patent, asphere |
| 16 | 4.786 | 0.311 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 1.862 | 0.3 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.902 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.035834 | 6.8568E-04 | 1.0611E-04 | 8.9128E-04 | -3.9861E-05 | -8.9248E-04 | 8.7506E-04 | -3.8092E-04 |
| 3 | 99 | -5.3708E-02 | 1.3561E-01 | -1.755E-01 | 1.3635E-01 | -6.5279E-02 | 1.911E-02 | -3.2162E-03 |
| 4 | -25.926 | -4.1232E-02 | 1.2532E-01 | -1.5092E-01 | 8.6179E-02 | -1.1558E-02 | -1.3272E-02 | 7.9803E-03 |
| 5 | -13.148 | -1.0086E-02 | 2.5927E-02 | -1.3884E-02 | -3.831E-02 | 7.2139E-02 | -5.5084E-02 | 2.2211E-02 |
| 6 | -99 | -2.146E-02 | 1.8065E-02 | -7.3372E-03 | -1.8628E-02 | 5.2436E-02 | -5.355E-02 | 2.7857E-02 |
| 7 | 18.69 | -3.4143E-02 | 3.9184E-02 | -4.607E-02 | 4.9336E-02 | -2.1994E-02 | -9.3639E-03 | 1.5211E-02 |
| 8 | -2.8833 | 5.4566E-02 | -4.8446E-02 | -2.2442E-02 | 9.8657E-02 | -1.283E-01 | 9.4692E-02 | -4.093E-02 |
| 9 | 68.705 | 5.9585E-02 | -5.5783E-02 | -1.6451E-02 | 9.8282E-02 | -1.4856E-01 | 1.3373E-01 | -7.3747E-02 |
| 10 | -37.167 | 5.3902E-02 | -1.0424E-01 | 1.2741E-01 | -1.2311E-01 | 8.3221E-02 | -3.6573E-02 | 9.8581E-03 |
| 11 | -73.793 | 1.6734E-02 | -3.7476E-02 | 3.1682E-02 | -1.3263E-02 | -7.0083E-03 | 1.3443E-02 | -7.8145E-03 |
| 12 | 19.251 | -1.553E-02 | -1.3678E-02 | 4.2005E-02 | -5.5093E-02 | 4.293E-02 | -2.1574E-02 | 6.6915E-03 |
| 13 | 0.28764 | 9.1611E-02 | -1.8815E-01 | 2.2935E-01 | -1.879E-01 | 1.0578E-01 | -4.0793E-02 | 1.0164E-02 |
| 14 | -54.493 | 8.3962E-02 | -1.6109E-01 | 1.7078E-01 | -1.2715E-01 | 6.6436E-02 | -2.3957E-02 | 5.6039E-03 |
| 15 | -0.22252 | 2.7402E-02 | -2.8945E-02 | 1.449E-02 | -5.1163E-03 | 1.2592E-03 | -2.2772E-04 | 3.0073E-05 |
| 16 | -51.532 | -1.0731E-01 | 4.2277E-02 | -1.2418E-02 | 3.1194E-03 | -7.4076E-04 | 1.483E-04 | -1.953E-05 |
| 17 | -8.1334 | -8.5895E-02 | 3.9198E-02 | -1.3728E-02 | 3.5268E-03 | -6.6217E-04 | 8.8097E-05 | -7.7552E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.2535E-05 | -7.4046E-06 |
| 3 | 2.5836E-04 | -4.8507E-06 |
| 4 | -1.8319E-03 | 1.6005E-04 |
| 5 | -4.6858E-03 | 4.1064E-04 |
| 6 | -7.4205E-03 | 8.0585E-04 |
| 7 | -6.373E-03 | 9.2808E-04 |
| 8 | 9.5445E-03 | -9.2088E-04 |
| 9 | 2.2776E-02 | -3.036E-03 |
| 10 | -1.4818E-03 | 9.3745E-05 |
| 11 | 2.1118E-03 | -2.2597E-04 |
| 12 | -1.1376E-03 | 7.963E-05 |
| 13 | -1.4498E-03 | 8.9004E-05 |
| 14 | -7.5817E-04 | 4.4879E-05 |
| 15 | -2.6243E-06 | 1.1316E-07 |
| 16 | 1.4051E-06 | -4.1603E-08 |
| 17 | 4.0127E-07 | -9.1832E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.132 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.0 deg | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
