# Miniature camera lens, 4 elements, 4.79 mm, f/2.1

- lens: US8503112B2/embodiment-3
- source: US8503112B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.79
- f_number: 2.1
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.79 mm at f/2.1, with a
half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9466 | 0.78 | 1.53 / 55.8 | element 1, asphere |
| 2 | -31.25 | 0.05 | air | asphere |
| 3 | infinity | 0.821 | air | stop |
| 4 | 12.5 | 0.393 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.7512 | 0.17 | air | asphere |
| 6 | -23.7921 | 2.198 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.31988 | 0.095 | air | asphere |
| 8 | 3.0628 | 0.743 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.03026 | 1.2 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19727 | -7.33388E-03 | -1.07196E-03 | -3.00491E-03 | 1.17702E-03 | -5.4389E-04 | 0 | 0 |
| 2 | -1 | -1.56104E-02 | -8.19252E-03 | 2.59569E-03 | -2.04136E-03 | 3.6676E-04 | 0 | 0 |
| 4 | -1 | -1.11832E-01 | 4.26939E-02 | -3.86726E-02 | 1.52964E-02 | -3.48922E-03 | 0 | 0 |
| 5 | -3.97482 | -6.31839E-02 | 1.3928E-02 | -4.11234E-03 | 3.21658E-04 | 4.62439E-06 | 0 | 0 |
| 6 | 83 | 3.8178E-02 | -4.42618E-02 | 3.23748E-02 | -1.50341E-02 | 4.23539E-03 | -6.45928E-04 | 4.10478E-05 |
| 7 | -3.11828 | -3.20284E-02 | 1.6235E-03 | 1.83835E-04 | -7.00756E-05 | 1.7321E-05 | 5.54363E-07 | 0 |
| 8 | -14.6842 | -3.06491E-02 | -1.60063E-03 | 6.45929E-04 | 1.41811E-05 | -1.36466E-05 | 1.99732E-07 | -3.14882E-07 |
| 9 | -3.77578 | -2.68326E-02 | 2.25418E-03 | 1.44495E-04 | -9.20982E-05 | 1.31228E-05 | -9.86069E-07 | 3.18006E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.79 | mm | 0.0192 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
