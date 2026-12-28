# Wide-angle lens, 4 elements, 0.66 mm

- lens: US10816779B2/embodiment-7
- source: US10816779B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.66
- f_number: not given
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.66 mm, with a half
field of 61.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -424.9978 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.445 | 0.5345 | air | asphere |
| 3 | 0.6862 | 0.5882 | 1.73 / 29 | element 2, asphere |
| 4 | 5.2123 | 0.3121 | air | asphere |
| 5 | infinity | 0.0501 | air | stop in the patent, stop |
| 6 | -231.0644 | 0.2667 | 1.5 / 69.2 | 5 in the patent, element 3 |
| 7 | -1.8361 | 0.0545 | air | 6 in the patent, asphere |
| 8 | -65.3611 | 0.5996 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.8345 | 0.1797 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10 | 2.3974E-02 | -4.3517E-03 | 5.9793E-04 | 1.7367E-06 |
| 2 | -0.8803 | -7.8139E-01 | 3.7971E-01 | -3.4547E-01 | 9.5767E-02 |
| 3 | -0.883 | -2.0681E-01 | -4.4696E-01 | 3.3855E-01 | -8.1318E-02 |
| 4 | 0.00000000000000077802 | -1.8355E-01 | 3.9193E-01 | -5.8039E-01 | 2.7825E-01 |
| 7 | -1.7037 | -1.8402E+00 | 2.1193E+01 | -5.4949E+01 | 2.8616E+01 |
| 8 | 0.0000000000022171 | -2.1734E+00 | 1.2391E+01 | -2.604E+01 | 1.8816E+01 |
| 9 | 0.1117 | 9.9263E-02 | -8.6777E-02 | -3.0331E-01 | 1.7638E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.66 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.72 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
