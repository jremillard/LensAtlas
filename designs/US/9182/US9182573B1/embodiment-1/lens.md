# Wide-angle lens, 5 elements, 2.803 mm, f/1.9

- lens: US9182573B1/embodiment-1
- source: US9182573B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.803
- f_number: 1.9
- half_field_deg: 45.97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.803 mm at f/1.9, with a half field of 45.97 degrees.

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
- Half field: 45.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.033 | 0.37 | 1.533 / 55.7 | element 1, stop, asphere |
| 2 | 3.998 | 0.14 | air | asphere |
| 3 | 2.171 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 4 | 2.095 | 0.19 | air | asphere |
| 5 | -150 | 0.71 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.547 | 0.39 | air | asphere |
| 7 | -0.46 | 0.23 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.763 | 0.03 | air | asphere |
| 9 | 0.83 | 0.73 | 1.533 / 55.7 | element 5, asphere |
| 10 | 1.136 | 0.46 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.8787 | -4.9592E-02 | 2.2252E-02 | -9.8445E-02 | -5.5987E-02 | 3.3592E-01 | -4.0937E-01 | 0 |
| 2 | -14.104 | -1.7055E-01 | 2.0936E-01 | -6.1239E-01 | 8.6595E-01 | -6.8138E-01 | -1.8464E-01 | 2.0777E-01 |
| 3 | 2.8477 | -3.8452E-01 | -3.8061E-02 | 6.6957E-02 | -8.145E-01 | 1.5779E+00 | -1.4622E+00 | 0 |
| 4 | -11.827 | -7.6841E-02 | -2.2596E-01 | 1.5018E-01 | 2.6363E-02 | -1.9741E-01 | 8.4767E-02 | 0 |
| 5 | -50 | -7.6257E-02 | -6.5637E-02 | -2.776E-04 | -1.4499E-01 | 2.0014E-01 | -5.2435E-02 | 1.9649E-04 |
| 6 | -6.9746 | -3.1698E-01 | 1.4708E-01 | -2.3439E-01 | 3.1881E-01 | -2.6104E-01 | 8.9314E-02 | 1.5282E-03 |
| 7 | -3.3234 | -3.8208E-01 | 2.8458E-01 | -4.2538E-02 | 3.9228E-02 | -9.2176E-02 | 3.4781E-02 | 2.1598E-03 |
| 8 | -3.8577 | -2.2762E-01 | 1.6513E-01 | 3.3499E-02 | -7.5497E-02 | 2.2883E-02 | 9.4024E-04 | 0 |
| 9 | -6.2988 | -3.169E-02 | -3.6603E-02 | 1.2488E-02 | -1.2872E-03 | -5.0974E-04 | 1.4618E-04 | 0 |
| 10 | -4.0284 | -2.3734E-02 | -1.2984E-02 | 7.3857E-03 | -1.9162E-03 | 2.3328E-04 | -1.1149E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.803 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.28 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 653.123 | mm | 5.22 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.926 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.532 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
