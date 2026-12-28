# Miniature camera lens, 6 elements, 4.818 mm, f/2.05

- lens: US9766430B2/example-3
- source: US9766430B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.818
- f_number: 2.05
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.818 mm at f/2.05, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.127 | air | stop |
| 2 | 2.47253 | 1.02 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 19.45475 | 0.167 | air | asphere |
| 4 | 172.31331 | 0.235 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 5.44063 | 0.309 | air | asphere |
| 6 | 7.51054 | 0.589 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -24.79021 | 0.791 | air | asphere |
| 8 | -4.38383 | 0.528 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.5086 | 0.043 | air | asphere |
| 10 | 56.30255 | 0.449 | 1.6335 / 23.62 | element 5, asphere |
| 11 | 8.63204 | 0.419 | air | asphere |
| 12 | -33.87098 | 0.542 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 2.03878 | 0.582 | air | asphere |
| 14 | infinity | 0.214 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.749293 | -3.7881002E-02 | 2.7394353E-01 | -1.2524247E+00 | 3.089929E+00 | -4.0672522E+00 | 1.8775409E+00 | 1.9866826E+00 |
| 3 | -5.4523794 | -6.3095377E-03 | -9.1301187E-02 | -4.5335513E-02 | 5.6988264E-01 | -7.4969497E-01 | -1.2055746E-01 | 8.2184172E-01 |
| 4 | -336.32739 | -7.0416777E-02 | 4.8514553E-02 | 2.6576287E-02 | -1.3936248E-01 | 2.6210126E-01 | -1.2821923E-01 | -1.7370786E-01 |
| 5 | -20.202039 | -3.1869943E-02 | 6.3761377E-02 | -1.1452742E-01 | 2.9082832E-01 | -3.5653666E-01 | 2.5797238E-01 | -1.6956246E-01 |
| 6 | 13.884788 | -1.0186567E-01 | 1.8465532E-01 | -1.1617516E-01 | -2.9773106E-01 | 5.3440577E-01 | -2.1685698E-01 | -1.5628259E-01 |
| 7 | 17.174546 | -1.3262877E-01 | 4.2982618E-01 | -6.3352212E-01 | 1.9023297E-01 | 4.0299744E-01 | -2.651979E-01 | -1.8988911E-01 |
| 8 | -165.30053 | -4.0840368E-01 | 6.2865735E-01 | -8.3101309E-02 | -4.625908E-01 | 2.7753923E-01 | 5.991688E-02 | -4.6277829E-02 |
| 9 | -1.16789934 | 1.2636458E-01 | 1.6846272E-01 | -4.4221173E-01 | 2.3233621E-01 | 9.5174682E-02 | -1.3174269E-01 | 2.0645943E-02 |
| 10 | -4.2013726 | 2.6715175E-01 | -2.0936661E-01 | -4.3797063E-02 | 2.6426259E-02 | 4.4663069E-02 | -2.0685669E-02 | -1.4762369E-03 |
| 11 | -6.6426851 | 1.2171591E-01 | -3.4686107E-02 | -1.3274056E-01 | 9.3466982E-02 | -3.3258603E-02 | 2.6100169E-02 | -1.5736448E-02 |
| 12 | -26.64741 | 6.2198936E-02 | -1.2839227E-01 | 1.6088585E-02 | 4.0088944E-02 | -1.4124318E-02 | -1.121009E-03 | 5.7886914E-04 |
| 13 | -4.4503748 | -3.328974E-02 | -3.7176536E-02 | 2.9869893E-02 | 8.9278158E-03 | -1.1055401E-02 | 1.8906811E-03 | 2.8744556E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -3.2093933E+00 | 1.224781E+00 | 5.9303572E-01 | -7.0053488E-01 | 2.3197331E-01 | -2.5638319E-02 |
| 3 | -1.6461909E-01 | -6.1657465E-01 | 3.3743744E-01 | 1.7866516E-01 | -1.9521616E-01 | 4.5241488E-02 |
| 4 | 1.6174882E-01 | 4.4945409E-02 | -7.0959798E-02 | 5.8443609E-03 | 8.8384393E-03 | -1.9761431E-03 |
| 5 | -1.6528194E-02 | 2.818864E-01 | -2.7819588E-01 | 6.0497037E-02 | 3.8924048E-02 | -1.5910162E-02 |
| 6 | 1.3516401E-01 | -2.7140093E-02 | 4.5915878E-02 | -3.604143E-02 | -9.8416442E-03 | 1.0542526E-02 |
| 7 | 1.2236571E-01 | 1.3000822E-01 | -8.9200585E-02 | -2.2431086E-02 | 2.5443964E-02 | -4.1762152E-03 |
| 8 | -4.3324485E-02 | 1.8152878E-02 | 1.3212051E-02 | -8.1668095E-03 | 9.2963147E-04 | 8.9463815E-05 |
| 9 | 1.8371451E-02 | -1.4557773E-03 | -5.1630673E-03 | 1.611887E-03 | 2.333788E-05 | -4.1987354E-05 |
| 10 | -1.6830858E-03 | 3.8623525E-03 | -2.1707981E-03 | 6.9903733E-04 | -1.311526E-04 | 1.0385195E-05 |
| 11 | 5.1462792E-03 | -2.5966386E-03 | 1.5479994E-03 | -4.6990473E-04 | 6.0517908E-05 | -2.2508002E-06 |
| 12 | 1.1483421E-04 | 7.9285094E-05 | -7.5309207E-05 | 1.7824717E-05 | -1.4977064E-06 | 1.4552297E-08 |
| 13 | 2.6321042E-05 | -4.8228308E-05 | 2.2293424E-06 | 1.2840374E-06 | 1.9616189E-08 | -2.6348499E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.818 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.05 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
