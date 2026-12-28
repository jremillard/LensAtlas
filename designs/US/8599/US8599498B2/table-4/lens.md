# Miniature camera lens, 5 elements, 5.66 mm, f/3

- lens: US8599498B2/table-4
- source: US8599498B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.66
- f_number: 3
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 5.66 mm at f/3, with a half
field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.213945 | 0.999 | 1.53 / 55.8 | element 1, asphere |
| 2 | 10.347306 | 0.07 | air | asphere |
| 3 | 1.820451 | 0.359 | 1.633 / 23.4 | element 2, asphere |
| 4 | 1.051801 | 1.109 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 6.617491 | 0.628 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.675155 | 0.415 | air | asphere |
| 8 | 5.654344 | 0.478 | 1.633 / 23.4 | element 4, asphere |
| 9 | 3.51006 | 0.6 | air | asphere |
| 10 | -3.561431 | 1.011 | 1.53 / 55.8 | element 5, asphere |
| 11 | -6.463534 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.365664 | -4.84203E-03 | -6.06288E-03 | 7.25397E-04 | 6.81978E-05 | -1.72862E-06 | 0 | 0 |
| 2 | 22.8398 | -3.36296E-03 | 9.17259E-03 | -6.37005E-03 | 2.04943E-03 | -2.30263E-04 | 0 | 0 |
| 3 | 0.0177365 | -6.4141E-02 | 8.44817E-02 | -4.34774E-02 | 8.61614E-03 | -9.05963E-04 | 0 | 0 |
| 4 | -0.0911314 | -1.24991E-01 | 1.03755E-01 | -6.86605E-02 | -1.40912E-02 | -9.40184E-03 | 0 | 0 |
| 6 | -100 | 2.5771E-02 | -2.67081E-01 | 7.50552E-01 | -1.36344E+00 | 8.28063E-01 | 0 | 0 |
| 7 | -1.53416 | -1.63657E-01 | -3.3423E-02 | 1.24733E-01 | -1.83911E-01 | 3.59911E-02 | 0 | 0 |
| 8 | -100 | -1.75618E-01 | -9.45696E-02 | 6.10633E-02 | -1.92431E-02 | -8.86395E-03 | 7.92495E-03 | 0 |
| 9 | 0.855594 | -1.00705E-01 | -4.50422E-02 | 7.19854E-02 | -4.3251E-02 | 1.25925E-02 | -1.59411E-03 | 0 |
| 10 | 0.647926 | 3.11179E-02 | -1.26168E-02 | 6.47357E-03 | -1.67302E-03 | 6.96899E-05 | 2.29323E-05 | -9.45958E-07 |
| 11 | 6.34296 | -8.19822E-02 | 1.02585E-02 | -1.18246E-03 | 2.80278E-04 | -1.21854E-05 | -6.85169E-06 | 4.5656E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.66 | mm | 0.0226 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.01 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.02 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
