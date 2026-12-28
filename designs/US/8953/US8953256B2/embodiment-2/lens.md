# Miniature camera lens, 5 elements, 4.113 mm, f/2.25

- lens: US8953256B2/embodiment-2
- source: US8953256B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.113
- f_number: 2.25
- half_field_deg: 34.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.113 mm at f/2.25, with a half field of 34.48
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.845 | 0.608 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -4.393 | 0.095 | air | stop, asphere |
| 3 | -2.102 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -212.277 | 0.101 | air | asphere |
| 5 | 1.388 | 0.28 | 1.6355 / 23.91 | element 3, asphere |
| 6 | 1.583 | 0.712 | air | asphere |
| 7 | -2.469 | 0.733 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.977 | 0.08 | air | asphere |
| 9 | -10.894 | 0.682 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.378 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9842 | -5.715E-02 | 2.102E-02 | -1.53E-01 | 1.676E-01 | -1.602E-01 | 4.858E-02 | 6.101E-03 |
| 2 | 0 | 2.348E-02 | -8.071E-02 | 5.64E-02 | -6.562E-02 | 2.901E-02 | 3.63E-02 | -3.029E-02 |
| 3 | 0 | 3.012E-01 | -3.507E-01 | 3.163E-01 | 7.621E-02 | -4.525E-01 | 4.78E-01 | -1.844E-01 |
| 4 | 0 | -8.405E-03 | 1.011E-02 | 1.695E-02 | -1.728E-02 | 7.311E-02 | -4.959E-02 | -7.202E-03 |
| 5 | 0 | -3.014E-01 | 1.13E-01 | -3.377E-01 | 4.988E-01 | -2.576E-01 | 2.886E-02 | -2.165E-03 |
| 6 | 0 | -1.27E-02 | -2.65E-01 | 2.23E-01 | 2.457E-02 | -9.562E-02 | 3.92E-02 | -4.937E-03 |
| 7 | 0 | 2.622E-02 | 3.26E-03 | -3.201E-02 | 1.373E-01 | -1.82E-01 | 1.071E-01 | -2.652E-02 |
| 8 | -0.6299 | 2.635E-01 | -1.898E-01 | 1.494E-01 | -3.424E-02 | 5.057E-04 | -2.247E-03 | 9.662E-04 |
| 9 | 0 | -5.715E-02 | 9.641E-03 | 1.923E-02 | -1.11E-02 | 2.512E-03 | -2.322E-04 | 2.142E-06 |
| 10 | -8.705 | -8.875E-02 | 4.784E-02 | -2.236E-02 | 7.197E-03 | -1.491E-03 | 1.763E-04 | -9.006E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.113 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.516 | mm | 0.0201 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.343 | mm | 0.0267 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.583 | mm | 0.0207 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.48 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
