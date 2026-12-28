# Miniature camera lens, 7 elements, 5.488 mm, f/1.75

- lens: US11874443B2/embodiment-3
- source: US11874443B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.488
- f_number: 1.75
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.488 mm at f/1.75, with a half field
of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.631 | air | stop in the patent, stop |
| 2 | 2.173 | 0.868 | 1.4866 / 84.47 | 1 in the patent, element 1, asphere |
| 3 | 7.771 | 0.082 | air | 2 in the patent, asphere |
| 4 | 5.502 | 0.294 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.149 | 0.444 | air | 4 in the patent, asphere |
| 6 | 124.774 | 0.305 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 26.912 | 0.26 | air | 6 in the patent, asphere |
| 8 | 20.615 | 0.477 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -22.126 | 0.642 | air | 8 in the patent, asphere |
| 10 | 3.611 | 0.3 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 2.518 | 0.31 | air | 10 in the patent, asphere |
| 12 | 2.955 | 0.52 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -17.433 | 0.569 | air | 12 in the patent, asphere |
| 14 | -42.251 | 0.416 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 2.156 | 0.586 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 0.312 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74438 | 2.4006E-02 | -4.9761E-02 | 1.0079E-01 | -1.1757E-01 | 8.4969E-02 | -3.7852E-02 | 9.9444E-03 |
| 3 | -56.141 | -1.3097E-02 | 5.4893E-02 | -1.0149E-01 | 1.3103E-01 | -1.1185E-01 | 6.1563E-02 | -2.1043E-02 |
| 4 | 9.101 | -2.2532E-02 | 2.7703E-03 | 5.6567E-02 | -1.2071E-01 | 1.3874E-01 | -9.6735E-02 | 4.058E-02 |
| 5 | 5.4081 | -1.5253E-02 | 1.8978E-02 | -1.7558E-02 | 1.9952E-02 | -1.7408E-02 | 1.1892E-02 | -6.0535E-03 |
| 6 | -98.725 | -5.4893E-02 | 7.1303E-02 | -1.8796E-01 | 3.089E-01 | -3.2133E-01 | 2.1043E-01 | -8.3404E-02 |
| 7 | -99.9 | -4.3074E-02 | -1.8163E-03 | 4.1445E-02 | -9.7201E-02 | 1.2019E-01 | -8.637E-02 | 3.6288E-02 |
| 8 | -91.849 | -3.923E-02 | 3.2951E-02 | -4.9555E-02 | 3.1919E-02 | -1.8104E-03 | -1.0613E-02 | 6.6747E-03 |
| 9 | -67.584 | -4.4546E-02 | 4.3575E-02 | -7.1093E-02 | 7.4648E-02 | -5.5374E-02 | 2.7961E-02 | -9.0132E-03 |
| 10 | -99.9 | -3.0507E-02 | -2.0231E-02 | 5.0569E-02 | -4.409E-02 | 2.0428E-02 | -5.6547E-03 | 9.3261E-04 |
| 11 | -26.927 | -1.0063E-01 | 4.6347E-02 | -6.5985E-03 | -4.5463E-03 | 2.5472E-03 | -5.8365E-04 | 7.2519E-05 |
| 12 | -2.6268 | -2.6456E-02 | 8.4073E-04 | -3.1144E-03 | 1.0049E-03 | -1.4682E-04 | -6.5514E-06 | 6.6472E-06 |
| 13 | -0.30956 | 1.0162E-01 | -5.3759E-02 | 1.3422E-02 | -1.9857E-03 | 1.2972E-04 | 8.1235E-06 | -2.1567E-06 |
| 14 | 85.405 | -7.5076E-02 | 2.0435E-02 | -3.2006E-03 | 3.8125E-04 | -3.605E-05 | 2.5009E-06 | -1.1429E-07 |
| 15 | -7.5608 | -5.4621E-02 | 1.7615E-02 | -4.3353E-03 | 7.3585E-04 | -8.1908E-05 | 5.8099E-06 | -2.5245E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.3673E-03 | 7.0387E-05 |
| 3 | 4.0845E-03 | -3.4867E-04 |
| 4 | -9.3342E-03 | 8.9263E-04 |
| 5 | 2.1282E-03 | -3.2504E-04 |
| 6 | 1.8207E-02 | -1.6448E-03 |
| 7 | -8.1265E-03 | 7.373E-04 |
| 8 | -1.6456E-03 | 1.4701E-04 |
| 9 | 1.6567E-03 | -1.2998E-04 |
| 10 | -8.4201E-05 | 3.2139E-06 |
| 11 | -4.8437E-06 | 1.3749E-07 |
| 12 | -9.0814E-07 | 3.9064E-08 |
| 13 | 1.4801E-07 | -3.5779E-09 |
| 14 | 3.0145E-09 | -3.4552E-11 |
| 15 | 6.1295E-09 | -6.3784E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.488 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.5 deg | 5.25 | mm | 0.105 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
