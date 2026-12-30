# Miniature camera lens, 6 elements, 3.41 mm, f/1.8

- lens: US9411131B2/embodiment-3
- source: US9411131B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at
f/1.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.97426 | 0.496431 | 1.565 / 58 | element 1, asphere |
| 2 | -6.15514 | 0.05 | air | asphere |
| 3 | infinity | 0.002361 | air | stop |
| 4 | 2.04468 | 0.324758 | 1.565 / 54.5 | element 2, asphere |
| 5 | 1.93884 | 0.615634 | air | asphere |
| 6 | -3.22426 | 0.3 | 1.607 / 26.6 | element 3, asphere |
| 7 | 6.42088 | 0.05 | air | asphere |
| 8 | 4.5411 | 1.1937 | 1.565 / 58 | element 4, asphere |
| 9 | -10.4719 | 0.162917 | air | asphere |
| 10 | -12.8231 | 0.724083 | 1.565 / 58 | element 5, asphere |
| 11 | -1.13294 | 0.05 | air | asphere |
| 12 | 2.69118 | 0.688028 | 1.565 / 54.5 | element 6, asphere |
| 13 | 0.92239 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.534576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 17.21715 | 9.49691E-04 | -1.2844E-02 | -4.01831E-03 | 1.43968E-03 | 0 | 0 |
| 2 | -1.163963 | 1.99939E-02 | -8.34662E-03 | -8.73713E-03 | 7.21924E-03 | 0 | 0 |
| 4 | -6.508204 | 1.55525E-02 | 1.98405E-03 | -1.60859E-02 | 1.65413E-02 | 0 | 0 |
| 5 | -7.148286 | -2.75884E-02 | -3.71821E-02 | 1.87766E-03 | -6.39579E-03 | 0 | 0 |
| 6 | 3.84376 | -5.25772E-02 | -7.7788E-02 | 1.98523E-02 | -3.59274E-02 | 0 | 0 |
| 7 | -33.691666 | -4.31395E-03 | -1.03052E-02 | 2.44174E-03 | 3.47042E-05 | 0 | 0 |
| 8 | -34.864589 | 8.70535E-03 | 4.28171E-03 | -1.90627E-03 | 1.30895E-04 | 0 | 0 |
| 9 | 28.303501 | -3.66696E-02 | -3.23338E-03 | 7.22243E-05 | 1.2796E-04 | 0 | 0 |
| 10 | 25.617079 | -2.78838E-03 | 3.07224E-03 | -2.75941E-03 | -6.73084E-04 | 7.70838E-04 | -1.91247E-04 |
| 11 | -2.655519 | -1.61932E-02 | 7.05722E-03 | 7.14135E-04 | -2.92983E-04 | -3.36043E-05 | 2.20027E-05 |
| 12 | -20.157262 | -2.38904E-02 | -6.09639E-03 | 1.75471E-03 | 2.59934E-04 | -8.16052E-05 | 4.33474E-06 |
| 13 | -3.95828 | -4.40998E-02 | 1.05125E-02 | -2.40215E-03 | 1.21236E-04 | 2.78226E-05 | -2.84058E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.446 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 615.525 | mm | 4.92 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.495 | mm | 0.028 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.772 | mm | 0.0462 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.151 | mm | 0.0172 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3912 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 9, 10,
  11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
