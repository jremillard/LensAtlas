# Miniature camera lens, 6 elements, 3.843 mm, f/1.73

- lens: US11106013B2/embodiment-3
- source: US11106013B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.843
- f_number: 1.73
- half_field_deg: 36.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Imaging optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.843 mm at f/1.73, with a half
field of 36.58 degrees.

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
- Half field: 36.579 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.49 | air | stop in the patent, stop |
| 2 | 1.488 | 0.79 | 1.5209 / 84.31 | 1 in the patent, element 1, asphere |
| 3 | 4.866 | 0.096 | air | 2 in the patent, asphere |
| 4 | 4.238 | 0.23 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.235 | 0.282 | air | 4 in the patent, asphere |
| 6 | -238.69 | 0.476 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -229.329 | 0.101 | air | 6 in the patent, asphere |
| 8 | 19.364 | 0.319 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 6.766 | 0.199 | air | 8 in the patent, asphere |
| 10 | 5.076 | 0.73 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.512 | 0.139 | air | 10 in the patent, asphere |
| 12 | -5.297 | 0.365 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.235 | 0.516 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.284 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2609 | -2.5705E-03 | 9.1178E-02 | -2.6472E-01 | 4.6252E-01 | -4.4885E-01 | 2.3049E-01 | -4.8719E-02 |
| 3 | 15.7741 | -4.697E-02 | -9.8658E-02 | 3.8562E-01 | -6.7442E-01 | 6.2543E-01 | -3.0242E-01 | 5.5351E-02 |
| 4 | 9.6249 | -1.3054E-01 | 6.1546E-02 | 9.9465E-02 | -2.4223E-01 | 2.7334E-01 | -1.6111E-01 | 3.8577E-02 |
| 5 | 9.3643 | -1.2801E-01 | 1.4915E-01 | -4.3785E-01 | 1.1821E+00 | -1.848E+00 | 1.4793E+00 | -4.7929E-01 |
| 6 | -500.4531 | -1.193E-01 | 1.4597E-01 | -7.5935E-01 | 1.6613E+00 | -2.0528E+00 | 1.2984E+00 | -3.1846E-01 |
| 7 | 498.8896 | -1.6453E-01 | -1.1501E-01 | 9.5554E-01 | -2.7844E+00 | 3.8207E+00 | -2.5413E+00 | 6.6444E-01 |
| 8 | -102.7092 | -2.3767E-01 | -7.9179E-03 | 7.1741E-01 | -1.778E+00 | 2.0181E+00 | -1.1043E+00 | 2.2855E-01 |
| 9 | 12.9947 | -2.4858E-01 | 1.6395E-01 | -8.4132E-02 | 2.8348E-02 | 1.1944E-02 | -1.3719E-02 | 3.0265E-03 |
| 10 | -34.6658 | 1.3676E-02 | -8.2584E-02 | 5.1216E-02 | -3.3266E-02 | 1.153E-02 | -1.7684E-03 | 1.7483E-04 |
| 11 | -9.9795 | 9.9511E-02 | -4.2765E-02 | -6.1594E-03 | 6.3629E-03 | -1.4129E-03 | 1.1683E-04 | -1.9179E-06 |
| 12 | -1.8816 | -1.4924E-01 | 8.7806E-02 | -2.5986E-02 | 6.4947E-03 | -1.391E-03 | 1.8732E-04 | -1.0801E-05 |
| 13 | -9.9602 | -1.2137E-01 | 6.7385E-02 | -2.8087E-02 | 7.3114E-03 | -1.1409E-03 | 1.0145E-04 | -4.023E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.843 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.798 | mm | 0.0304 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.511 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10504.785 | mm | 84 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.922 | mm | 0.135 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.218 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.828 | mm | 0.0146 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -22.7428), `f_element4` (calculated -17.0749):
  printed value about 1% off what the rounded table gives.
