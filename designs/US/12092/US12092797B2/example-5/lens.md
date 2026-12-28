# Telephoto lens, 7 elements, 27 mm, f/3.73

- lens: US12092797B2/example-5
- source: US12092797B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27
- f_number: 3.73
- half_field_deg: 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system". It has
7 elements and 14 aspheric surfaces. The focal length is 27 mm at f/3.73, with a half field of 5.8
degrees.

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
- Half field: 5.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 7.7834 | 1.1714 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 4.8694 | 0.382 | air | 2 in the patent, asphere |
| 4 | 5.8658 | 1.2094 | 1.66 / 21.5 | 3 in the patent, element 2, asphere |
| 5 | 6.1191 | 0.75 | air | 4 in the patent, asphere |
| 6 | 5.5854 | 3 | 1.5 / 81.6 | 5 in the patent, element 3, asphere |
| 7 | -9.595 | 0.2 | air | 6 in the patent, asphere |
| 8 | -19.6833 | 2.0034 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -49.2686 | 0.4537 | air | 8 in the patent, asphere |
| 10 | -12.2428 | 3 | 1.64 / 23.9 | 9 in the patent, element 5, asphere |
| 11 | 70.4905 | 3.7858 | air | 10 in the patent, asphere |
| 12 | -20.2516 | 3 | 1.66 / 21.5 | 11 in the patent, element 6, asphere |
| 13 | -7.9899 | 0.4853 | air | 12 in the patent, asphere |
| 14 | -9.9152 | 0.6285 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 25.296 | 7.2182 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.62 / 64.2 | 15 in the patent |
| 17 | infinity | 0.6001 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.2631E-04 | -1.5704E-05 | -1.6258E-07 | 1.0145E-08 | 2.9317E-09 | 0 | 0 |
| 3 | -1.239 | -2.4085E-04 | -6.5513E-05 | -3.0437E-06 | 1.8407E-07 | 4.4662E-09 | 0 | 0 |
| 4 | 0.048 | -7.8064E-04 | -3.5066E-05 | 1.6402E-06 | 2.087E-07 | -1.0207E-08 | 0 | 0 |
| 5 | 0.473 | -9.9492E-04 | -9.7713E-06 | 2.9504E-06 | 4.6704E-07 | -3.0404E-08 | 8.0383E-10 | 0 |
| 6 | -0.8351 | -1.2362E-03 | -4.2182E-05 | -5.1624E-06 | -1.568E-07 | -2.3701E-08 | 0 | 0 |
| 7 | -20.628 | -7.1418E-04 | 1.4537E-05 | -3.7218E-07 | -3.599E-07 | -5.331E-09 | 0 | 0 |
| 8 | -95.9149 | -3.4551E-04 | -5.1422E-05 | 6.1184E-06 | 2.3398E-06 | -1.6582E-07 | 0 | 0 |
| 9 | 99 | -7.2973E-04 | -1.3533E-04 | -2.0117E-06 | 2.236E-06 | -1.7163E-07 | 0 | 0 |
| 10 | -14.6117 | 1.146E-03 | -5.6433E-05 | -1.3608E-05 | -1.4398E-06 | 1.2306E-07 | 0 | 0 |
| 11 | 99 | 2.6731E-04 | 8.7358E-06 | -5.091E-06 | -5.9827E-06 | 8.8949E-07 | -2.6629E-08 | 0 |
| 12 | -5.9739 | -2.1698E-03 | 5.7645E-04 | -1.015E-03 | 9.1043E-04 | -5.093E-04 | 1.773E-04 | -3.7281E-05 |
| 13 | -16.997 | -4.3431E-03 | 3.807E-03 | -4.8878E-03 | 3.838E-03 | -1.8526E-03 | 5.5076E-04 | -9.8609E-05 |
| 14 | -99 | -2.6932E-02 | 1.5275E-02 | -1.4395E-02 | 1.0387E-02 | -4.9206E-03 | 1.4719E-03 | -2.6838E-04 |
| 15 | -98.4658 | -1.3882E-02 | 4.5401E-03 | -3.696E-03 | 2.4449E-03 | -1.0318E-03 | 2.6897E-04 | -4.2218E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 4.3392E-06 | -2.1407E-07 |
| 13 | 9.7378E-06 | -4.0596E-07 |
| 14 | 2.7122E-05 | -1.1572E-06 |
| 15 | 3.6474E-06 | -1.3218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.74 | mm | 0.222 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 74.39 | mm | 0.595 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.58 | mm | 0.0606 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -61.45 | mm | 0.492 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.03 | mm | 0.128 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.28 | mm | 0.146 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -12.95 | mm | 0.104 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.8 deg | 2.75 | mm | 0.055 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
