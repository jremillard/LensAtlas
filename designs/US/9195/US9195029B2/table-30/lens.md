# Miniature camera lens, 6 elements, 5.183 mm

- lens: US9195029B2/table-30
- source: US9195029B2
- example: Table 30, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.183
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.183 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 2.8129 | 0.582 | 1.547 / 56.1 | element 1, asphere |
| 3 | -100 | 0.112 | air | asphere |
| 4 | 9.0359 | 0.526 | 1.547 / 56.1 | element 2, asphere |
| 5 | -3.8048 | 0.1 | air | asphere |
| 6 | -4.5721 | 0.736 | 1.62 / 25.6 | element 3, asphere |
| 7 | 6.8279 | 0.518 | air | asphere |
| 8 | -1.9263 | 0.777 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.5686 | 0.119 | air | asphere |
| 10 | -1.9306 | 0.52 | 1.547 / 56.1 | element 5, asphere |
| 11 | -2.7908 | 0.395 | air | asphere |
| 12 | 2.1374 | 0.8 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.4874 | 0.556 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.547 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.5E-02 | -2E-03 | -3.9E-02 | 3.6E-02 | -2.5E-02 | 7E-03 |
| 3 | 0 | -3.3E-02 | -1.2E-02 | -2.6E-02 | 2.5E-02 | -8E-03 | 1E-03 |
| 4 | 0 | -1.6E-02 | 1E-03 | -2.5E-02 | 2.6E-02 | -3E-03 | -1E-03 |
| 5 | -1.024 | -2.3E-02 | 1E-03 | -1.5E-02 | 1.9E-02 | -6E-03 | 1E-03 |
| 6 | 0 | 1.8E-02 | -2.1E-02 | 9E-03 | 6E-03 | -3E-03 | 0 |
| 7 | 0 | 4.9E-02 | -1.2E-02 | 8E-03 | -3E-03 | 2E-03 | 0 |
| 8 | -4.751 | -1.02E-01 | 5.6E-02 | -1.8E-02 | 1E-02 | -2E-03 | 0 |
| 9 | -0.64 | -1.8E-02 | 4.3E-02 | -1.7E-02 | 6E-03 | -1E-03 | 0 |
| 10 | 0 | 3E-02 | -8E-03 | -2E-03 | 0 | 0 | 0 |
| 11 | 0 | -1.9E-02 | -1E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -3.986 | -8.8E-02 | 2.8E-02 | -6E-03 | 1E-03 | 0 | 0 |
| 13 | -3.408 | -5E-02 | 1.5E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18292 | mm | 0.0207 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.01632 | mm | 0.0401 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.97111 | mm | 0.0398 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.311 | mm | 0.0345 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.74698 | mm | 0.07 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.576 | mm | 0.117 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.839 | mm | 0.127 | printed | TABLE-US-00030 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.40308 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, focal
  lengths of the elements, conic constants, distance to the image, aspheric terms.
- K is taken as the usual conic constant (the aspheric formula is not in the text). The coefficients
  are printed to only 3 decimals.
- **Doubtful value** `bf` (calculated 1.39605): printed 1.40308 is the table's own sum 0.556 + 0.300
  + 0.547; the paraxial focus of the rounded radii and indices is 0.007 shorter.
- Index: the patent does not say for which light it is. 2 of the 3 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
