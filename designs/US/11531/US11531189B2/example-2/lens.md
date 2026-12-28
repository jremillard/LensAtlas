# Wide-angle lens, 8 elements, 4.28 mm, f/2.35

- lens: US11531189B2/example-2
- source: US11531189B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.35
- half_field_deg: 49.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 16 aspheric surfaces. The focal length is 4.28 mm at f/2.35, with a half field of
49.2 degrees.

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
- Half field: 49.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1224 | air | stop in the patent, stop |
| 2 | 2.9136 | 0.2862 | 1.55 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | 4.6783 | 0.0847 | air | 2 in the patent, asphere |
| 4 | 2.8521 | 0.2 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.2787 | 0.1957 | air | 4 in the patent, asphere |
| 6 | 62.3749 | 0.5678 | 1.76 / 45.6 | 5 in the patent, element 3, asphere |
| 7 | -2.0652 | 0.025 | air | 6 in the patent, asphere |
| 8 | 5.4825 | 0.2 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.5996 | 0.8076 | air | 8 in the patent, asphere |
| 10 | -2.0074 | 0.2012 | 1.55 / 56.11 | 9 in the patent, element 5, asphere |
| 11 | -2.7278 | 0.2039 | air | 10 in the patent, asphere |
| 12 | -1.3116 | 0.416 | 1.55 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | -1.1842 | 0.025 | air | 12 in the patent, asphere |
| 14 | 4.5 | 0.7088 | 1.64 / 25.92 | 13 in the patent, element 7, asphere |
| 15 | 4.16 | 0.7305 | air | 14 in the patent, asphere |
| 16 | -8.934 | 0.4133 | 1.55 / 23.84 | 15 in the patent, element 8, asphere |
| 17 | 6.4995 | 0.5494 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.52 / 64.17 | 17 in the patent |
| 19 | infinity | 0.148 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.9329 | -4.8356E-02 | 1.1923E-01 | -9.8362E-01 | 3.973E+00 | -9.8005E+00 | 1.4966E+01 | -1.3787E+01 |
| 3 | -18.9235 | -6.0044E-03 | -1.5757E-01 | 1.1431E+00 | -5.022E+00 | 1.36E+01 | -2.2671E+01 | 2.2589E+01 |
| 4 | -2.4352 | -1.0194E-01 | -2.4478E-02 | -1.2806E-02 | 2.5321E-01 | -1.5442E+00 | 4.4329E+00 | -6.8738E+00 |
| 5 | 0.8909 | -9.3747E-02 | -6.552E-02 | 3.455E-01 | -1.3946E+00 | 3.32E+00 | -4.8663E+00 | 4.2837E+00 |
| 6 | 99 | -1.8637E-02 | 6.853E-03 | -5.2022E-02 | 1.0758E-01 | -1.1761E-02 | -3.2157E-01 | 5.5411E-01 |
| 7 | -0.1734 | -2.1517E-02 | 1.0701E-01 | -4.3324E-01 | 8.6527E-01 | -1.1936E+00 | 1.1882E+00 | -8.0331E-01 |
| 8 | 14.4381 | -1.8014E-01 | 4.1706E-01 | -1.0009E+00 | 1.5932E+00 | -1.7437E+00 | 1.2994E+00 | -6.1931E-01 |
| 9 | -0.4625 | -1.8791E-01 | 2.9822E-01 | -4.7492E-01 | 5.2741E-01 | -3.9732E-01 | 1.9549E-01 | -5.4651E-02 |
| 10 | 0.1891 | -2.3179E-01 | 3.7923E-01 | -6.718E-01 | 1.1037E+00 | -1.1378E+00 | 7.4906E-01 | -3.2165E-01 |
| 11 | -0.2409 | -2.0423E-01 | 3.5864E-01 | -4.8025E-01 | 4.3436E-01 | -1.9908E-01 | 2.9226E-02 | 9.292E-03 |
| 12 | -1.0283 | 1.8755E-01 | -3.3059E-02 | -1.3946E-01 | 2.0175E-01 | -1.3997E-01 | 5.7196E-02 | -1.3812E-02 |
| 13 | -1.1097 | 1.3394E-01 | -1.2258E-01 | 1.0545E-01 | -3.412E-02 | -9.2751E-03 | 1.1335E-02 | -3.8554E-03 |
| 14 | 0.5715 | -7.6605E-02 | -1.9902E-02 | 5.0229E-02 | -3.3279E-02 | 1.2516E-02 | -2.9804E-03 | 4.4591E-04 |
| 15 | -58.5492 | -6.6128E-03 | -1.8769E-02 | 1.5167E-02 | -5.7075E-03 | 1.2666E-03 | -1.7691E-04 | 1.5413E-05 |
| 16 | 1.3344 | -1.732E-03 | 1.4203E-03 | -1.4786E-04 | -5.3944E-05 | 1.7262E-05 | -2.0495E-06 | 1.2272E-07 |
| 17 | -1.5087 | -2.4731E-02 | 5.9788E-03 | -1.0352E-03 | 9.773E-05 | -5.5131E-06 | 2.3556E-07 | -8.7856E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.0109E+00 | -1.5093E+00 |
| 3 | -1.2208E+01 | 2.7076E+00 |
| 4 | 5.5168E+00 | -1.8169E+00 |
| 5 | -2.0842E+00 | 4.2728E-01 |
| 6 | -3.7773E-01 | 9.436E-02 |
| 7 | 3.2304E-01 | -5.6367E-02 |
| 8 | 1.6845E-01 | -1.9887E-02 |
| 9 | 6.1238E-03 | 1.6063E-04 |
| 10 | 8.3403E-02 | -9.8549E-03 |
| 11 | -4.043E-03 | 4.304E-04 |
| 12 | 1.7613E-03 | -8.5752E-05 |
| 13 | 6.0125E-04 | -3.6489E-05 |
| 14 | -3.8252E-05 | 1.4298E-06 |
| 15 | -7.6942E-07 | 1.6828E-08 |
| 16 | -3.7058E-09 | 4.5017E-11 |
| 17 | 2.0912E-10 | -1.7636E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.38 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.78 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.44 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.37 | mm | 0.083 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -459.96 | mm | 3.68 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.2 deg | 5.15 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element6` (calculated 10.2686): computed with more exact indices than the
  two-decimal ones printed.
- **Doubtful value** `ih` (calculated 4.98662): the printed height may be that of the image sensor,
  or a rounded field angle.
