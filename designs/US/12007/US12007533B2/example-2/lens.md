# Miniature camera lens, 7 elements, 4.25 mm, f/1.49

- lens: US12007533B2/example-2
- source: US12007533B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 1.49
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including seven lenses of +−++−+−, ++−+−+−, +−−+−+−, +−+−++− or +−++++− refractive powers".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.25 mm at f/1.49, with a half field
of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.62 | air | stop in the patent, stop |
| 2 | 1.932 | 0.7721 | 1.56 / 58.4 | 1 in the patent, element 1, asphere |
| 3 | 3.4875 | 0.0533 | air | 2 in the patent, asphere |
| 4 | 5.0989 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 5.2059 | 0.1673 | air | 4 in the patent, asphere |
| 6 | 4.8064 | 0.23 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 4.6844 | 0.2561 | air | 6 in the patent, asphere |
| 8 | -94.2153 | 0.5579 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -6.676 | 0.5188 | air | 8 in the patent, asphere |
| 10 | 3.8124 | 0.2943 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 3.2361 | 0.1831 | air | 10 in the patent, asphere |
| 12 | 9.6028 | 0.5126 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -3.574 | 0.703 | air | 12 in the patent, asphere |
| 14 | -3.6772 | 0.23 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 2.4874 | 0.1693 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2421 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2279 | -4.052E-03 | -9.1336E-03 | 2.6237E-02 | -5.4901E-02 | 7.0776E-02 | -5.7063E-02 | 2.7448E-02 |
| 3 | -1 | -8.4141E-02 | -3.2966E-02 | 1.5248E-01 | -2.8155E-01 | 3.7535E-01 | -3.1817E-01 | 1.5735E-01 |
| 4 | -2.4649 | -9.3591E-02 | -9.697E-03 | 2.5677E-01 | -5.4908E-01 | 7.1628E-01 | -5.9131E-01 | 2.9312E-01 |
| 5 | 1.1841 | -3.6037E-02 | 5.0912E-02 | 1.2075E-02 | 1.1161E-01 | -5.1198E-01 | 7.8562E-01 | -6.1339E-01 |
| 6 | -2.7458 | -5.885E-02 | 3.9857E-02 | -6.5528E-02 | 7.4782E-02 | -7.4184E-02 | 5.4861E-02 | -3.3972E-02 |
| 7 | 6.04 | -5.0053E-02 | 3.0882E-02 | -1.225E-01 | 3.4609E-01 | -6.3069E-01 | 7.1293E-01 | -4.8462E-01 |
| 8 | 15.9105 | -3.7223E-02 | -1.3211E-02 | 3.8181E-02 | -1.2088E-01 | 1.3855E-01 | -5.282E-02 | -3.4214E-02 |
| 9 | 1.7366 | -4.9812E-02 | 1.0423E-02 | -3.7867E-02 | 6.052E-02 | -7.1047E-02 | 5.1514E-02 | -2.2578E-02 |
| 10 | -1.5846 | -4.3672E-02 | -8.2404E-02 | 1.3604E-01 | -1.006E-01 | 3.6506E-02 | -4.7642E-03 | -8.8852E-04 |
| 11 | -24.1217 | 1.1078E-01 | -2.95E-01 | 3.0963E-01 | -1.904E-01 | 7.2274E-02 | -1.7067E-02 | 2.4258E-03 |
| 12 | 0.9655 | 1.3295E-01 | -2.0125E-01 | 1.3922E-01 | -6.3134E-02 | 2.0084E-02 | -4.5892E-03 | 7.0609E-04 |
| 13 | -0.2477 | 1.1358E-01 | -5.3768E-02 | 8.263E-04 | 1.121E-02 | -5.6199E-03 | 1.33E-03 | -1.7067E-04 |
| 14 | -0.1672 | -8.8973E-02 | 4.5641E-02 | -1.7157E-02 | 6.2066E-03 | -1.5605E-03 | 2.3988E-04 | -2.1664E-05 |
| 15 | -0.5367 | -1.6231E-01 | 8.8265E-02 | -3.6968E-02 | 1.0665E-02 | -2.0617E-03 | 2.5862E-04 | -2.0052E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -7.205E-03 | 7.8036E-04 |
| 3 | -4.1297E-02 | 4.4321E-03 |
| 4 | -7.874E-02 | 8.7718E-03 |
| 5 | 2.4548E-01 | -3.956E-02 |
| 6 | 1.8416E-02 | -4.3715E-03 |
| 7 | 1.8435E-01 | -2.9814E-02 |
| 8 | 3.5641E-02 | -8.4009E-03 |
| 9 | 5.474E-03 | -5.663E-04 |
| 10 | 3.5545E-04 | -3.1648E-05 |
| 11 | -1.8837E-04 | 6.0781E-06 |
| 12 | -6.3033E-05 | 2.4016E-06 |
| 13 | 1.1443E-05 | -3.1493E-07 |
| 14 | 1.0617E-06 | -2.1873E-08 |
| 15 | 8.6934E-07 | -1.6072E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 200.26 | mm | 1.6 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1096.43 | mm | 8.77 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.13 | mm | 0.105 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -40.37 | mm | 0.323 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.4 deg | 4.12 | mm | 0.0824 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -1068.85): very weak element with index printed to two
  decimals, too coarse to reproduce -1096.43.
- **Doubtful value** `ih` (calculated 4.23285): the printed height may be that of the image sensor,
  or a rounded field angle.
