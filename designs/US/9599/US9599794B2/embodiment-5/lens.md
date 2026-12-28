# Wide-angle lens, 5 elements, 3.065 mm, f/2

- lens: US9599794B2/embodiment-5
- source: US9599794B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.065
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.065 mm at f/2,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.66747 | 0.431952 | 1.632 / 23.4 | element 1, asphere |
| 2 | 84.562 | 0.069027 | air | asphere |
| 3 | infinity | -0.01908 | air | stop |
| 4 | 2.69269 | 0.2 | 1.607 / 23.4 | element 2, asphere |
| 5 | 1.55934 | 0.100242 | air | asphere |
| 6 | 4.70055 | 2.25 | 1.565 / 58 | element 3, asphere |
| 7 | -0.9237 | 0.05 | air | asphere |
| 8 | -1.04152 | 0.598757 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.29923 | 0.585336 | air | asphere |
| 10 | -3.36408 | 0.348098 | 1.607 / 23.4 | element 5, asphere |
| 11 | 2.49287 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.187776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20.409862 | 8.72174E-02 | 1.86456E-01 | -6.39583E-01 | 1.16587E+00 | -1.0128E+00 | 3.60468E-01 |
| 2 | -50 | 1.82767E-01 | -3.08069E-01 | 1.58756E+00 | -4.3991E+00 | 6.21485E+00 | -3.31305E+00 |
| 4 | -25.275868 | -6.50662E-02 | 2.56544E-01 | -9.80983E-01 | 1.51705E+00 | -1.09419E+00 | 2.97785E-01 |
| 5 | -10.360545 | 1.40014E-03 | -5.81609E-02 | 1.80683E-01 | -5.94848E-01 | 7.61806E-01 | -3.55213E-01 |
| 6 | 15.506475 | -3.72628E-02 | 3.26572E-02 | 1.28574E-01 | -4.63607E-01 | 4.88346E-01 | -1.8536E-01 |
| 7 | -1.645885 | 6.80061E-02 | -5.70807E-02 | 8.54659E-03 | 1.64631E-03 | -1.35234E-03 | 2.38182E-04 |
| 8 | -1.405897 | -1.32198E-02 | 5.7014E-03 | -2.17676E-03 | 1.30469E-03 | 6.51734E-04 | -3.69938E-04 |
| 9 | -0.666247 | -4.25923E-03 | 1.40484E-02 | 2.25448E-03 | 3.95482E-06 | -4.82939E-05 | -1.45207E-06 |
| 10 | 0.996858 | 1.02826E-02 | -1.41432E-02 | 3.68819E-03 | -5.04344E-04 | 1.09487E-04 | -2.43801E-05 |
| 11 | -5.109491 | -2.56356E-02 | 2.23066E-03 | -1.30581E-04 | -6.10154E-07 | -1.25194E-07 | -2.78538E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06494 | mm | 0.0123 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.00737 | mm | 0.0481 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.49171 | mm | 0.0519 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.59254 | mm | 0.0127 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.28928 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element4` (calculated -95.3381): nearly powerless meniscus, so the focal
  length is very sensitive to rounding/index; calc differs by a few percent.
