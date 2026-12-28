# Miniature camera lens, 5 elements, 3.736 mm, f/2.05

- lens: US9651757B2/embodiment-2
- source: US9651757B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.736
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.736 mm at
f/2.05, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29314 | air | stop |
| 2 | 1.55019 | 0.485702 | 1.5441 / 56.1 | element 1, asphere |
| 3 | 5.57808 | 0.573897 | air | asphere |
| 4 | -4.51338 | 0.431526 | 1.5441 / 56.1 | element 2, asphere |
| 5 | -1.72725 | 0.104831 | air | asphere |
| 6 | -1.02096 | 0.23 | 1.6425 / 22.465 | element 3, asphere |
| 7 | -2.06286 | 0.393512 | air | asphere |
| 8 | 3.40929 | 0.606578 | 1.6142 / 25.59 | element 4, asphere |
| 9 | -2.88795 | 0.385878 | air | asphere |
| 10 | -2.18563 | 0.201715 | 1.5441 / 56.1 | element 5, asphere |
| 11 | 3.34847 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.594835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.014137 | 3.50872E-03 | 3.73889E-03 | -4.63034E-03 | 3.10388E-03 | -4.70632E-02 | 8.8925E-02 | -6.77938E-02 |
| 3 | -9.617622 | 5.26325E-03 | -9.55385E-03 | -2.6621E-02 | -8.42124E-03 | 1.32845E-01 | -3.9188E-01 | 4.02388E-01 |
| 4 | -6.992485 | -1.02501E-01 | -2.18613E-02 | -9.76049E-02 | 1.97474E-02 | 6.53677E-02 | -4.33721E-02 | -1.41837E-01 |
| 5 | -3.9719 | -9.08359E-02 | 7.98399E-02 | -1.29003E-01 | -4.53549E-02 | -8.17092E-03 | 3.50727E-02 | 2.04185E-02 |
| 6 | -2.261144 | 2.14378E-02 | 7.05677E-02 | -1.02874E-01 | -1.35856E-03 | -2.88475E-02 | 1.63909E-02 | 4.8713E-02 |
| 7 | -1.066389 | 3.03418E-02 | 6.17927E-03 | 8.46591E-03 | 1.38731E-02 | 2.17513E-03 | -5.76279E-03 | -6.16033E-03 |
| 8 | -15.633165 | -3.36733E-02 | -2.4662E-03 | -1.24603E-04 | -1.0177E-05 | -3.52464E-05 | -2.72652E-06 | 1.62638E-06 |
| 9 | -23.312562 | -1.37877E-03 | -6.62558E-04 | -3.78081E-04 | -6.46074E-05 | -7.8848E-06 | -3.67304E-06 | -7.08326E-07 |
| 10 | -0.140216 | 2.55377E-04 | 5.33694E-03 | 1.88047E-03 | -7.89433E-05 | -1.95736E-04 | -1.17001E-05 | 6.2677E-06 |
| 11 | -49.59024 | -2.40682E-02 | 5.23907E-04 | 8.11577E-05 | -5.4566E-05 | -5.51843E-06 | 4.55719E-08 | 1.22706E-07 |

| surface | A18 |
|---|---|
| 2 | 2.52211E-03 |
| 3 | -1.56641E-01 |
| 4 | 1.11366E-01 |
| 5 | -1.71945E-02 |
| 6 | -4.566E-02 |
| 7 | 4.34621E-03 |
| 8 | 5.46949E-08 |
| 9 | 6.90943E-08 |
| 10 | 5.64306E-07 |
| 11 | -2.48651E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73617 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.77218 | mm | 0.0302 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.86006 | mm | 0.0389 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.4178 | mm | 0.0273 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.62445 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.39184 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
