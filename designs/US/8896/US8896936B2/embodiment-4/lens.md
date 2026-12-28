# Miniature camera lens, 5 elements, 3.51 mm, f/2.8

- lens: US8896936B2/embodiment-4
- source: US8896936B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.51 mm at f/2.8, with a
half field of 30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.019 | 0.641 | 1.603 / 60.6 | element 1, asphere |
| 2 | 4.72 | 0.062 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | -2.251 | 0.265 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.771 | 0.3 | air | asphere |
| 6 | -4.293 | 0.33 | 1.64 / 23.3 | element 3, asphere |
| 7 | -6.237 | 0.121 | air | asphere |
| 8 | -1.028 | 0.27 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.64 | 0.05 | air | asphere |
| 10 | -16.154 | 0.845 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.358 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.3928 | 3.695E-01 | -2.1191E-01 | 2.0713E-01 | -3.4094E-01 | 4.8315E-01 | -8.25E-01 |
| 2 | -6.4806 | -1.1905E-01 | -1.6898E-01 | -2.2297E-01 | 2.111E-01 | 1.3865E+00 | -2.3392E+00 |
| 4 | -1 | 2.5522E-01 | 2.3619E-02 | 2.7993E-01 | -4.0495E-01 | -3.8337E+00 | 1.4302E+01 |
| 5 | -1 | 5.026E-01 | 2.4774E-01 | 5.8336E-01 | -1.8386E-01 | 6.9581E+00 | -2.9946E+00 |
| 6 | -18.01 | -2.8108E-01 | -7.0185E-02 | -2.3701E+00 | 6.2087E+00 | -1.0927E+01 | 0 |
| 7 | 40.025 | -1.1334E-01 | -7.9578E-02 | -1.1517E-02 | -7.4028E-02 | 1.0039E-01 | 8.9569E-02 |
| 8 | -0.41978 | 2.5637E-01 | 1.53E-01 | -2.2703E-01 | 2.9609E-01 | -1.6234E-01 | 2.7045E-02 |
| 9 | -6.6458 | -5.9628E-03 | 1.5364E-01 | -1.2509E-01 | 5.9053E-02 | -2.1543E-02 | 4.5222E-03 |
| 10 | -1 | -8.3416E-02 | 1.285E-02 | 2.1824E-02 | -6.7556E-04 | -1.6154E-03 | -5.7964E-04 |
| 11 | -1 | -4.1169E-02 | -1.7045E-02 | 5.4576E-03 | 2.996E-05 | -7.658E-04 | 1.6661E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.37 | mm | 0.075 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.05 | mm | 0.184 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.66 | mm | 0.245 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
