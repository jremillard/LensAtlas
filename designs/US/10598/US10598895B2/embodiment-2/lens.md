# Miniature camera lens, 7 elements, 3.774 mm, f/2.2

- lens: US10598895B2/embodiment-2
- source: US10598895B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.774
- f_number: 2.2
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.774 mm at f/2.2, with a half field of
38.45 degrees.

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
- Half field: 38.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 25.4797 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 12.6588 | 0.114 | air | 2 in the patent, asphere |
| 4 | 2.5325 | 0.579 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.0478 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.488 | 0.2 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.071 | 0.55 | air | 6 in the patent, asphere |
| 8 | 13.6529 | 0.438 | 1.7174 / 29.5 | 7 in the patent, element 4, asphere |
| 9 | 3.8479 | 0.17 | air | 8 in the patent, asphere |
| 10 | -13.1769 | 1.06 | 1.5388 / 56.07 | 9 in the patent, element 5, asphere |
| 11 | -0.821 | 0.02 | air | 10 in the patent, asphere |
| 12 | 20.4661 | 0.2 | 1.755 / 51.16 | 11 in the patent, element 6, asphere |
| 13 | 3.4055 | 0.403 | air | 12 in the patent, asphere |
| 14 | 1.5679 | 0.2 | 1.5388 / 56.07 | 13 in the patent, element 7, asphere |
| 15 | 0.6535 | 0.571 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -97.562 | -4.6727E-02 | 7.2961E-02 | -4.7826E-02 | 1.9075E-02 | -5.5809E-02 | 9.7645E-02 | -5.3245E-02 |
| 3 | -26.538 | -8.4771E-02 | 1.3302E-01 | 2.9129E-02 | -2.331E-01 | 1.1148E-01 | 1.6564E-01 | -1.4396E-01 |
| 4 | -14.532 | 2.5472E-02 | 2.66E-03 | 1.2175E-02 | -7.7262E-02 | -7.9172E-02 | 2.2511E-01 | -1.5543E-01 |
| 5 | -14.264 | -6.8277E-02 | -6.4552E-02 | 1.2793E-01 | -1.6203E-01 | 6.5072E-03 | 9.5402E-02 | -5.3402E-02 |
| 6 | 0 | -6.3058E-02 | -7.2265E-02 | 9.6131E-02 | -7.5697E-02 | -3.4853E-02 | 8.4927E-02 | -2.4345E-02 |
| 7 | 0 | -6.4178E-02 | -5.4449E-02 | 4.3955E-02 | -2.9753E-02 | -2.6662E-02 | 4.2013E-02 | -9.8493E-03 |
| 8 | -96.29 | -1.2849E-01 | -5.1797E-03 | -1.8306E-02 | 2.7942E-02 | 1.3772E-02 | -3.3375E-02 | 1.3375E-02 |
| 9 | 5.5719 | -1.0024E-01 | 3.7061E-03 | 3.2413E-03 | 6.1087E-04 | 1.7794E-03 | -1.0847E-03 | 4.5264E-05 |
| 10 | 42.672 | 6.341E-04 | 2.1655E-02 | -8.9917E-03 | 6.322E-05 | 1.0619E-03 | 5.8293E-05 | -1.5927E-04 |
| 11 | -3.1777 | -7.625E-02 | 3.2704E-02 | -4.6694E-04 | -4.123E-04 | -1.0812E-04 | -3.6253E-05 | 1.643E-06 |
| 12 | 88.11 | -1.4893E-02 | -1.8223E-03 | -4.058E-04 | -2.6095E-04 | 2.1707E-05 | 1.0417E-05 | 1.0697E-06 |
| 13 | -30.272 | -1.6976E-02 | -1.7303E-03 | -1.7814E-04 | 1.5185E-05 | 5.4702E-06 | 9.4801E-07 | 1.7934E-07 |
| 14 | -28.785 | -4.3717E-02 | 1.8275E-03 | 3.6376E-04 | 1.5874E-05 | -1.6084E-06 | -4.22E-07 | -9.1929E-08 |
| 15 | -5.1295 | -3.7457E-02 | 5.4377E-03 | -4.0907E-04 | -8.0313E-06 | 7.6617E-07 | 2.5206E-07 | -1.9605E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.774 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.366 | mm | 0.299 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.485 | mm | 0.0279 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.223 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.565 | mm | 0.0605 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.572 | mm | 0.0126 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.419 | mm | 0.0434 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.245 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.455 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -37.7122), `f_element3` (calculated -15.3601): the
  patent's table of focal lengths is about 1% off the value from the element's own radii, thickness
  and index.
