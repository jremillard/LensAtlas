# Miniature camera lens, 6 elements, 2.02 mm, f/2.1

- lens: US10073249B2/embodiment-8
- source: US10073249B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: 2.1
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 2.02 mm at f/2.1, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.687 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.81 | 0.472 | air | asphere |
| 3 | infinity | -0.091 | air | stop |
| 4 | 1.371 | 0.538 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.549 | 0.344 | air | asphere |
| 6 | -1.095 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.091 | 0.03 | air | asphere |
| 8 | -0.818 | 0.499 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.616 | 0.288 | air | asphere |
| 10 | -0.664 | 0.352 | 1.64 / 23.3 | element 5, asphere |
| 11 | -0.679 | 0.03 | air | asphere |
| 12 | 3.788 | 0.35 | 1.64 / 23.3 | element 6, asphere |
| 13 | 0.856 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.8455 | 1.4843E-02 | 1.1601E-03 | 1.2216E-04 | 9.6288E-04 | -3.9061E-04 | 0 | 0 |
| 2 | -6.4994 | 5.4886E-03 | 5.3318E-03 | 1.3163E-02 | -4.128E-03 | -2.1335E-04 | 0 | 0 |
| 4 | 0.57027 | 2.8492E-02 | -2.0112E-01 | 3.5205E-01 | -2.0805E+00 | 5.1214E-01 | -8.4253E-01 | 0 |
| 5 | 1 | -1.4255E-01 | -6.7977E-01 | 2.0529E+00 | -6.8259E+00 | 6.649E+00 | -3.7835E+00 | 0 |
| 6 | -2.3791 | -6.2689E-01 | -3.8069E-02 | -2.2083E+00 | 8.9886E+00 | -1.4236E+01 | 7.866E+00 | 0 |
| 7 | -50 | -2.4133E-02 | 4.0095E-01 | -1.1579E+00 | 1.4765E+00 | -1.3777E+00 | 5.3086E-01 | 0 |
| 8 | -28.703 | 1.0269E-01 | 9.5798E-02 | -8.4598E-02 | -4.3876E-01 | 2.6767E-01 | -6.4012E-02 | 0 |
| 9 | -4.9094 | -6.7248E-01 | 1.1001E+00 | -8.9725E-01 | 5.7528E-01 | -5.1121E-02 | 0 | 0 |
| 10 | -8.3229 | -2.9662E-01 | 1.2285E+00 | -1.73E+00 | 1.4453E+00 | -7.8973E-01 | 2.6958E-01 | -4.3538E-02 |
| 11 | -5.4902 | -2.5031E-01 | 7.0559E-01 | -7.9393E-01 | 5.9509E-01 | -2.6633E-01 | 6.0374E-02 | -5.2845E-03 |
| 12 | -9.5149 | -2.6555E-01 | 6.1805E-02 | -7.5944E-03 | 1.1791E-02 | 1.7571E-03 | -1.6464E-04 | -9.272E-04 |
| 13 | -5.4816 | -1.5119E-01 | 5.1411E-02 | -1.3276E-02 | 1.2922E-03 | 3.964E-04 | -7.3042E-05 | -8.576E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 107.28 | mm | 0.858 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.1 | mm | 0.153 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 105.575): weak steep meniscus; the value lies within
  the spread that rounding of the printed radii, thickness and index allows.
