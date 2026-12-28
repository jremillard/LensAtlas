# Miniature camera lens, 5 elements, 3.26 mm, f/2.05

- lens: US10185128B2/embodiment-6
- source: US10185128B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.05
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.26 mm at f/2.05, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.241 | air | stop |
| 2 | 1.283 | 0.462 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.409 | 0.052 | air | asphere |
| 4 | 12.939 | 0.21 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.83 | 0.314 | air | asphere |
| 6 | 8.289 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 5.1 | 0.249 | air | asphere |
| 8 | -2.685 | 0.91 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.632 | 0.033 | air | asphere |
| 10 | 5.081 | 0.365 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.643 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.7154 | 1.4743E-01 | 1.0212E-01 | -6.6802E-01 | 1.4936E+00 | -1.7246E+00 | 4.0923E-01 | 0 |
| 3 | 9.6813 | -2.6604E-01 | 1.4233E-01 | 8.3564E-01 | -2.8883E+00 | 2.9645E+00 | -1.0545E+00 | 0 |
| 4 | 90 | -2.7044E-01 | 6.3687E-01 | 4.014E-01 | -2.8359E+00 | 3.6111E+00 | -1.2021E+00 | 0 |
| 5 | 24.441 | -8.4416E-02 | 6.6763E-02 | 3.0722E+00 | -1.2811E+01 | 2.2791E+01 | -1.5609E+01 | 0 |
| 6 | -42.381 | -3.8183E-01 | 5.5332E-01 | -1.7708E+00 | 2.9674E+00 | -2.8451E+00 | 9.6817E-01 | 0 |
| 7 | -22.054 | -2.973E-01 | 5.9147E-01 | -1.4571E+00 | 2.5587E+00 | -2.7207E+00 | 1.5737E+00 | -3.815E-01 |
| 8 | -31.417 | -3.118E-01 | 5.6324E-01 | -1.2642E+00 | 2.341E+00 | -2.326E+00 | 1.1503E+00 | -2.2826E-01 |
| 9 | -4.0809 | -3.083E-01 | 2.277E-01 | -3.3924E-02 | -2.4853E-01 | 3.1546E-01 | -1.397E-01 | 2.0966E-02 |
| 10 | -99 | -1.4829E-01 | 5.065E-02 | -2.7591E-03 | -1.6058E-03 | 3.6884E-04 | -3.0823E-05 | 8.7886E-07 |
| 11 | -6.0043 | -1.2777E-01 | 6.8555E-02 | -3.0072E-02 | 8.6387E-03 | -1.514E-03 | 1.4649E-04 | -5.9283E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.59 | mm | 0.0687 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -21.38 | mm | 0.171 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
