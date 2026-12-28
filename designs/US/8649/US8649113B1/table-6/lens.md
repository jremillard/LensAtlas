# Miniature camera lens, 5 elements, 1.68 mm, f/1.8

- lens: US8649113B1/table-6
- source: US8649113B1
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 1.8
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.68 mm at f/1.8, with a
half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.523 | 0.212 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.15 | 0.11 | air | asphere |
| 3 | infinity | -0.06 | air | stop |
| 4 | 0.989 | 0.423 | 1.566 / 61.1 | element 2, asphere |
| 5 | -5.785 | 0.207 | air | asphere |
| 6 | -1.764 | 0.2 | 1.634 / 23.8 | element 3, asphere |
| 7 | 9.801 | 0.065 | air | asphere |
| 8 | -2.393 | 0.466 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.548 | 0.03 | air | asphere |
| 10 | 1.126 | 0.376 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.49 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.6495 | -8.4024E-02 | 9.3628E-01 | -4.405E+00 | 9.8354E+00 | -5.5437E+00 | 0 | 0 |
| 2 | -8.7155 | -1.4275E-01 | -4.8681E-01 | 1.9264E+01 | -1.1734E+02 | 2.9842E+02 | 0 | 0 |
| 4 | -7.3605 | 1.5757E-01 | -9.2219E-01 | 1.388E+00 | 6.5949E+00 | 1.9939E-05 | 0 | 0 |
| 5 | 2.8962 | -8.4685E-01 | 7.6116E-01 | -1.365E+01 | 3.3102E+01 | 1.9924E-05 | 0 | 0 |
| 6 | -9.4514 | -2.5335E+00 | 3.7733E+00 | -4.8117E+01 | 2.4757E+02 | -3.4474E+02 | 0 | 0 |
| 7 | -30 | -1.2027E+00 | 1.4241E+00 | -9.8271E-01 | 7.7164E-01 | -1.3412E-01 | 0 | 0 |
| 8 | 9.0796 | 3.7949E-01 | -2.8423E+00 | 1.521E+01 | -5.1702E+01 | 1.1228E+02 | -1.4167E+02 | 8.2318E+01 |
| 9 | -1.8525 | -3.7972E-01 | -1.0438E-01 | 2.792E+00 | -4.9822E+00 | 2.5001E+00 | 1.3873E+01 | -1.6218E+01 |
| 10 | -1.7084 | -1.3366E+00 | 2.6365E+00 | -3.6904E+00 | 3.6529E+00 | -2.3332E+00 | 8.5449E-01 | -1.3607E-01 |
| 11 | -3.2981 | -7.3563E-01 | 1.4589E+00 | -2.0618E+00 | 1.878E+00 | -1.0513E+00 | 3.2352E-01 | -4.1413E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.48 | mm | 0.0758 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
