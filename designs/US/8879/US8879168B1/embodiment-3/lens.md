# Miniature camera lens, 4 elements, 1.31 mm, f/2.05

- lens: US8879168B1/embodiment-3
- source: US8879168B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 2.05
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.31 mm at f/2.05, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.004 | air | stop |
| 2 | 3.268 | 0.452 | 1.544 / 55.9 | element 1, asphere |
| 3 | -0.963 | 0.068 | air | asphere |
| 4 | -10.424 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.489 | 0.098 | air | asphere |
| 6 | -1.047 | 0.518 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.411 | 0.05 | air | asphere |
| 8 | 1.088 | 0.28 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.5 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.348 | -2.8684E-01 | -6.1649E+00 | 4.7883E+01 | -3.6032E+02 | 0 | 0 | 0 |
| 3 | -1 | -4.8796E+00 | 2.9166E+01 | -1.116E+02 | 1.2787E+02 | 0 | 0 | 0 |
| 4 | 10 | -8.2575E+00 | 3.2329E+01 | -4.5451E+01 | -3.3899E+02 | 1.12E+03 | 0 | 0 |
| 5 | -90 | -2.952E+00 | 1.1669E+01 | -2.7335E+01 | 2.2715E+01 | 0 | 0 | 0 |
| 6 | -5.3653 | -2.68E+00 | 2.472E+01 | -8.8206E+01 | 1.7955E+02 | -2.1135E+02 | 1.3319E+02 | -3.4655E+01 |
| 7 | -1.5455 | -7.4015E-01 | 4.8293E+00 | -1.7426E+01 | 4.8988E+01 | -5.8496E+01 | 2.31E+01 | 0 |
| 8 | -38.756 | 3.6178E-01 | -1.7712E+00 | 3.8348E+00 | -5.9033E+00 | 4.128E+00 | -1.0713E+00 | 5.0224E-02 |
| 9 | -5.3344 | -5.8971E-01 | 1.6589E+00 | -2.9957E+00 | 2.9644E+00 | -1.6841E+00 | 5.0376E-01 | -5.8251E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
