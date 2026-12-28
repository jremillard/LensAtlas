# Miniature camera lens, 5 elements, 4.213 mm, f/1.4

- lens: US9823442B2/embodiment-3
- source: US9823442B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.213
- f_number: 1.4
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.213 mm at
f/1.4, with a half field of 41 degrees.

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
- Half field: 40.999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 3.534657686 | 0.471 | 1.565 / 58 | element 1, asphere |
| 3 | 7.81236918 | 0.586 | air | asphere |
| 4 | 2.822626224 | 0.325 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.985209545 | 0.264 | air | asphere |
| 6 | 11.75336936 | 1.196 | 1.565 / 58 | element 3, asphere |
| 7 | -3.253909835 | 0.293 | air | asphere |
| 8 | -2.22284353 | 1.575 | 1.565 / 58 | element 4, asphere |
| 9 | -1.563798275 | 0.05 | air | asphere |
| 10 | 1.558231198 | 0.594 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.986694788 | 1.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.977068 | 1.098633E-02 | 2.319785E-03 | 2.996871E-03 | -3.691859E-03 | 2.091936E-03 | -4.122099E-04 |
| 3 | 21.1485 | -1.238072E-02 | 6.300502E-03 | -9.72252E-04 | -2.700887E-03 | 2.191996E-03 | -5.913398E-04 |
| 4 | -3.624664 | -7.985815E-02 | 9.603717E-03 | -2.768694E-03 | -4.948109E-03 | 4.524405E-03 | -1.269242E-03 |
| 5 | -4.92665 | -2.609518E-02 | -2.311708E-03 | 6.602582E-04 | 1.199751E-03 | -6.93658E-04 | 9.191768E-05 |
| 6 | 21.58932 | -1.403401E-02 | 7.68582E-03 | -1.263843E-03 | -5.047905E-04 | 1.346364E-04 | -2.169741E-05 |
| 7 | -2.922467 | -2.769946E-02 | 4.277374E-03 | 6.948186E-04 | -5.303332E-05 | 7.805994E-05 | -2.072787E-05 |
| 8 | -7.275649 | -4.962423E-02 | 1.200437E-02 | -8.291755E-04 | -4.18342E-06 | 6.047232E-05 | -1.170713E-05 |
| 9 | -3.083961 | -2.602788E-02 | 2.079945E-03 | -1.029695E-04 | -2.753477E-05 | 1.983467E-06 | 7.009877E-08 |
| 10 | -2.369355 | -3.222428E-02 | 2.328226E-03 | -2.902555E-04 | 1.919158E-05 | 1.336788E-06 | -3.167806E-07 |
| 11 | -2.49825 | -2.329897E-02 | 1.677384E-03 | -6.996538E-05 | -2.886734E-06 | 2.320962E-07 | -4.89097E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2125 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.953 | mm | 0.0876 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.06 | mm | 0.0965 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.991 | mm | 0.0399 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.975 | mm | 0.0558 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
