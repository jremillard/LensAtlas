# Miniature camera lens, 6 elements, 4.68 mm, f/2.2

- lens: US9733453B2/embodiment-7
- source: US9733453B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.68
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.68 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop |
| 2 | 2 | 0.738 | 1.544 / 55.9 | element 1, asphere |
| 3 | 36.837 | 0.14 | air | asphere |
| 4 | -31.746 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.809 | 0.333 | air | asphere |
| 6 | 28.928 | 0.495 | 1.544 / 55.9 | element 3, asphere |
| 7 | 12.073 | 0.146 | air | asphere |
| 8 | 4.229 | 0.644 | 1.544 / 55.9 | element 4, asphere |
| 9 | -28.503 | 0.5 | air | asphere |
| 10 | -1.187 | 0.484 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.582 | 0.052 | air | asphere |
| 12 | 1.325 | 0.75 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.14 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1973 | 6.3571E-04 | -1.4676E-03 | -2.5802E-03 | -1.4041E-03 | 1.2142E-03 | -1.957E-03 | 0 |
| 3 | 3 | -4.0532E-02 | 2.1186E-02 | -2.2903E-02 | 5.776E-03 | -1.2432E-03 | -5.1327E-04 | 0 |
| 4 | -30 | -4.512E-02 | 6.674E-02 | -2.7739E-02 | -1.6472E-02 | 2.2957E-02 | -6.5631E-03 | 0 |
| 5 | -30 | 2.003E-02 | 3.0872E-02 | -9.8569E-04 | -2.5071E-02 | 2.305E-02 | -4.4402E-03 | 0 |
| 6 | -30 | -3.7173E-02 | -2.8189E-02 | 4.6865E-02 | -5.3475E-02 | 2.3943E-02 | 0 | 0 |
| 7 | 3 | -8.5224E-02 | -4.2549E-03 | 4.537E-03 | -2.1764E-03 | 3.11E-03 | 0 | 0 |
| 8 | -1.023 | -6.9897E-02 | -1.2751E-02 | -3.7431E-03 | 1.5888E-04 | 1.067E-03 | 1.4605E-03 | -6.7243E-04 |
| 9 | -1 | -2.5438E-03 | -1.9929E-02 | -1.793E-05 | 2.2881E-03 | -6.0729E-04 | 3.5287E-05 | 0 |
| 10 | -7.8961 | -7.4898E-02 | -2.213E-03 | 1.6766E-02 | -4.1846E-03 | -1.0196E-05 | 9.032E-05 | -4.4949E-06 |
| 11 | -0.61896 | 2.4552E-02 | -1.9238E-02 | 6.5577E-03 | 1.4095E-03 | -2.1251E-04 | -1.3304E-04 | 2.0793E-05 |
| 12 | -6.3599 | -9.1022E-02 | 2.4757E-02 | -1.1218E-02 | 3.8341E-03 | -6.9667E-04 | 6.6076E-05 | -2.7209E-06 |
| 13 | -3.8954 | -4.6369E-02 | 1.1186E-02 | -2.6734E-03 | 4.653E-04 | -5.1885E-05 | 3.3063E-06 | -9.0921E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.51 | mm | 0.0521 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.48 | mm | 0.308 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.82 | mm | 0.0546 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.39 | mm | 0.123 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 36.98 | mm | 0.296 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
