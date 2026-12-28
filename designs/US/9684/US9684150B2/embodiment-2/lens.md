# Miniature camera lens, 5 elements, 2.208 mm, f/1.8

- lens: US9684150B2/embodiment-2
- source: US9684150B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.208
- f_number: 1.8
- half_field_deg: 39.11
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.208 mm at
f/1.8, with a half field of 39.11 degrees.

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
- Half field: 39.1112 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.077 | air | stop |
| 2 | 1.596346118 | 0.415 | 1.544 / 56.09 | element 1, asphere |
| 3 | 9.799679026 | 0.241 | air | asphere |
| 4 | 27.20048327 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 5 | 4.927306298 | 0.165 | air | asphere |
| 6 | -2.217991739 | 0.437 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.601631668 | 0.081 | air | asphere |
| 8 | -0.494558059 | 0.452 | 1.544 / 56.07 | element 4, asphere |
| 9 | -0.648544758 | 0.05 | air | asphere |
| 10 | 0.799335648 | 0.273 | 1.642 / 22.46 | element 5, asphere |
| 11 | 0.510023804 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.109412 | 9.304664E-02 | 1.147991E-01 | -1.008077E+00 | 4.544794E-01 | 4.670731E+00 | -9.479757E+00 |
| 3 | 46.20255 | -1.435205E-01 | -4.737235E-01 | 4.023246E-01 | -5.352139E-01 | -1.984102E+00 | 2.204165E+00 |
| 4 | 44.8696 | -4.742374E-01 | -3.264273E-01 | -1.458574E+00 | 6.656522E-01 | 5.458079E+00 | -4.363747E+00 |
| 5 | 27.83394 | -1.928007E-01 | -2.433524E-01 | -5.46749E-02 | -2.892558E-01 | 2.300004E+00 | -2.185685E+00 |
| 6 | 2.949427 | 2.003928E-02 | 1.501239E-01 | -1.956053E-01 | -2.539232E-01 | 3.836308E-01 | 5.44763E-02 |
| 7 | -2.07893 | -1.22175E-01 | 1.950643E-03 | 2.021436E-01 | 7.079253E-02 | -4.468861E-02 | 9.870236E-02 |
| 8 | -2.256121 | 1.425898E-02 | -9.963158E-02 | 9.770893E-02 | 8.265853E-02 | 2.800455E-01 | -2.404995E-01 |
| 9 | -2.967358 | -2.409051E-01 | 5.25018E-02 | 1.440424E-02 | -3.255741E-02 | -1.471224E-02 | 4.509015E-02 |
| 10 | -2.887789 | -3.28865E-01 | 1.374134E-01 | 6.682644E-03 | -3.558624E-02 | 1.283734E-02 | -1.634119E-03 |
| 11 | -2.873549 | -2.402465E-01 | 1.259234E-01 | -4.02008E-02 | 3.963189E-03 | 3.428511E-04 | -5.037307E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2085 | mm | 0.00883 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.43211 | mm | 0.0275 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.3242 | mm | 0.0746 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.3805 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 106.407 | mm | 0.851 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.45832 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -9.40581), `f_element4` (calculated 111.939):
  patent's element focal lengths are for its 555 nm reference wavelength, indices are d-line.
