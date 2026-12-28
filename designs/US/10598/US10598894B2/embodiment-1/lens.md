# Miniature camera lens, 7 elements, 3.921 mm, f/2.05

- lens: US10598894B2/embodiment-1
- source: US10598894B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.921
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.921 mm at f/2.05, with a half field of
37.5 degrees.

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
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 3.3832 | 0.18 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.324 | 0.14 | air | 2 in the patent, asphere |
| 4 | 3.2576 | 0.611 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -12.888 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.1255 | 0.304 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.2407 | 0.533 | air | 6 in the patent, asphere |
| 8 | 12.3878 | 0.475 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.7123 | 0.351 | air | 8 in the patent, asphere |
| 10 | -8.3171 | 1.049 | 1.729 / 54.04 | 9 in the patent, element 5, asphere |
| 11 | -1.1212 | 0.02 | air | 10 in the patent, asphere |
| 12 | 7.9536 | 0.343 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 4.4076 | 0.1 | air | 12 in the patent, asphere |
| 14 | 5.6476 | 0.184 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.0117 | 1.154 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.67 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.399 | -3.0212E-02 | 1.865E-03 | 6.52E-03 | 2.7576E-03 | -4.1883E-03 | 1.8198E-03 | 0 |
| 3 | -3.0505 | -1.9147E-02 | -4.8288E-03 | 1.4741E-02 | 5.2156E-03 | -1.37E-02 | 7.1197E-03 | 0 |
| 4 | -8.4676 | -2.2716E-02 | -3.2337E-02 | -2.5799E-02 | 2.1289E-03 | 1.8655E-02 | -2.3011E-02 | 0 |
| 5 | 122.07 | -8.472E-02 | -1.9228E-02 | -3.8167E-03 | 5.6327E-03 | -8.1108E-05 | -7.7359E-03 | 2.6304E-03 |
| 6 | 0 | -7.3056E-03 | 7.528E-03 | 7.5707E-03 | -4.5392E-03 | -1.0475E-04 | 2.0127E-04 | -2.4206E-04 |
| 7 | 0 | 7.86E-03 | 9.1251E-03 | 3.7904E-03 | -6.7545E-04 | -2.5297E-03 | 9.769E-04 | -8.9036E-04 |
| 8 | -92.314 | -1.1501E-01 | -9.6159E-03 | -1.3127E-02 | 8.2812E-03 | 7.1439E-03 | 1.2336E-03 | -2.3542E-03 |
| 9 | 8.1397 | -7.3166E-02 | -4.9944E-03 | 4.8893E-05 | -1.0099E-03 | 2.0556E-04 | 0 | 0 |
| 10 | 11.666 | -2.0685E-03 | 1.765E-02 | -7.7576E-03 | -1.0254E-04 | 3.6242E-04 | 0 | 0 |
| 11 | -4.0769 | -6.7079E-02 | 2.0556E-02 | -2.3132E-03 | 2.8991E-04 | 0 | 0 | 0 |
| 12 | 8.151 | -2.092E-02 | 1.8442E-03 | 1.3245E-04 | -4.5482E-05 | 0 | 0 | 0 |
| 13 | -1.2864 | -2.3072E-03 | -1.0592E-04 | -9.719E-06 | -4.6404E-07 | 0 | 0 | 0 |
| 14 | -0.49572 | 6.7752E-04 | -1.5351E-04 | -2.6261E-06 | 6.1462E-07 | 0 | 0 | 0 |
| 15 | -5.3509 | -1.0169E-02 | 1.973E-03 | -2.1355E-04 | 8.1561E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.921 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.763 | mm | 0.0941 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.825 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 62.77 | mm | 0.502 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.512 | mm | 0.0921 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.669 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.054 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.328 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.9935 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -11.8679), `f_element3` (calculated 63.5819),
  `f_element4` (calculated -11.6181): the patent's table of focal lengths is about 1% off the value
  from the element's own radii, thickness and index.
