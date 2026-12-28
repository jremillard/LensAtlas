# Miniature camera lens, 6 elements, 6.23 mm, f/1.5

- lens: US9977224B2/embodiment-6
- source: US9977224B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.23
- f_number: 1.5
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.23 mm at f/1.5, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.224 | air | stop |
| 2 | 2.229 | 1.793 | 1.535 / 55.8 | element 1, asphere |
| 3 | -6.4 | 0.147 | air | asphere |
| 4 | -6.988 | 0.207 | 1.671 / 19.5 | element 2, asphere |
| 5 | 19.518 | 0.069 | air | asphere |
| 6 | 4.04 | 0.367 | 1.535 / 55.8 | element 3, asphere |
| 7 | 2.617 | 1.114 | air | asphere |
| 8 | 69.131 | 0.342 | 1.639 / 23.3 | element 4, asphere |
| 9 | -7.579 | 0.054 | air | asphere |
| 10 | -3.227 | 0.39 | 1.583 / 30.2 | element 5, asphere |
| 11 | 11.687 | 0.118 | air | asphere |
| 12 | 5.446 | 1.2 | 1.671 / 19.5 | element 6, asphere |
| 13 | 6.097 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3053 | 1.277E-02 | -5.7648E-04 | 9.446E-04 | -2.2821E-04 | 2.2541E-05 | 0 | 0 |
| 3 | 7.9134 | 9.105E-02 | -5.388E-02 | 1.9526E-02 | -3.6552E-03 | 2.8968E-04 | 0 | 0 |
| 4 | -14.106 | 2.4043E-01 | -2.1405E-01 | 9.4325E-02 | -1.9901E-02 | 1.6205E-03 | 0 | 0 |
| 5 | -89.083 | 3.292E-01 | -2.3717E-01 | 2.3963E-02 | 3.9284E-02 | -1.0735E-02 | 0 | 0 |
| 6 | -10.436 | 1.8516E-01 | -6.2838E-02 | -8.4047E-02 | 7.4392E-02 | -1.5875E-02 | 0 | 0 |
| 7 | -5.5542 | 3.1173E-02 | 1.9963E-02 | -4.4309E-02 | 2.821E-02 | -6.371E-03 | 0 | 0 |
| 8 | -65.419 | -1.124E-01 | 9.556E-02 | -1.8283E-01 | 1.497E-01 | -8.102E-02 | 1.8809E-02 | 0 |
| 9 | -49.065 | -2.7593E-01 | 3.0789E-01 | -3.3762E-01 | 2.5483E-01 | -1.1347E-01 | 2.1091E-02 | 0 |
| 10 | -10.831 | -1.9605E-01 | 2.287E-01 | -2.2427E-01 | 1.7435E-01 | -7.7658E-02 | 1.3268E-02 | 0 |
| 11 | -21.517 | -4.7704E-02 | 1.0398E-02 | 3.4695E-03 | -6.499E-03 | 2.2119E-03 | -2.4512E-04 | 0 |
| 12 | -82.72 | -4.2763E-02 | -3.8864E-02 | 6.5118E-02 | -4.0835E-02 | 1.3226E-02 | -2.1648E-03 | 1.4088E-04 |
| 13 | 4.9021 | -6.5073E-02 | 1.5401E-02 | -4.5988E-03 | 1.2162E-03 | -2.3055E-04 | 2.6594E-05 | -1.4608E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.23 | mm | 0.0249 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.26 | mm | 0.122 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.71 | mm | 0.0857 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.29 | mm | 0.0343 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 43.69 | mm | 0.35 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
