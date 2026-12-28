# Wide-angle lens, 6 elements, 1.77 mm, f/2.42

- lens: US10649179B2/embodiment-5
- source: US10649179B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 2.42
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.77 mm at f/2.42, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.046 | 0.28 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.097 | 0.458 | air | asphere |
| 3 | infinity | -0.183 | air |  |
| 4 | 1.014 | 0.458 | 1.566 / 37.6 | element 2, asphere |
| 5 | 2.5 | 0.26 | air | asphere |
| 6 | infinity | 0.04 | air | stop |
| 7 | 74.973 | 0.36 | 1.545 / 56.1 | element 3, asphere |
| 8 | -1.962 | 0.118 | air | asphere |
| 9 | 2.25 | 0.572 | 1.545 / 56.1 | element 4, asphere |
| 10 | -1.087 | 0.084 | air | asphere |
| 11 | -0.601 | 0.27 | 1.639 / 23.5 | element 5, asphere |
| 12 | -1.664 | 0.3 | air | asphere |
| 13 | 1.073 | 0.75 | 1.544 / 56 | element 6, asphere |
| 14 | 1.283 | 0.35 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.9958E-01 | -1.4646E-01 | 9.1338E-02 | -3.7156E-02 | 8.6125E-03 | -8.4514E-04 | 0 |
| 2 | -6.7824 | 4.9078E-01 | -5.299E-01 | 5.9621E-01 | -1.6839E-01 | -1.2035E-01 | 5.1698E-02 | 0 |
| 4 | -2.7807 | -1.2761E-02 | -1.4096E-01 | 1.4623E-01 | -3.9593E-02 | 0 | 0 | 0 |
| 5 | -8.5071 | 8.552E-02 | 1.4145E-01 | -9.3943E-01 | 3.9558E+00 | -2.3031E+00 | 0 | 0 |
| 7 | -99 | -3.3575E-01 | -5.707E-01 | -7.7578E-01 | -2.1305E+00 | -1.2282E+01 | 0 | 0 |
| 8 | 0.077183 | -1.161E+00 | 2.1851E+00 | -7.4686E+00 | 1.4907E+01 | -2.016E+01 | 0 | 0 |
| 9 | -1.2838 | -8.5623E-01 | 1.5923E+00 | -4.4442E+00 | 1.3747E+01 | -2.2508E+01 | 1.3336E+01 | 0 |
| 10 | -2.0557 | 2.4577E-01 | -3.2781E+00 | 1.4201E+01 | -3.3103E+01 | 3.7104E+01 | -1.6515E+01 | 0 |
| 11 | -1.3069 | 1.1845E+00 | -3.2385E+00 | 1.0468E+01 | -2.4324E+01 | 2.6424E+01 | -1.0839E+01 | 0 |
| 12 | -5.0307 | 7.7241E-02 | 1.3149E+00 | -3.2483E+00 | 3.5185E+00 | -1.9717E+00 | 5.4986E-01 | -6.0177E-02 |
| 13 | -8.8644 | -1.08E-01 | 2.6347E-03 | 5.6587E-02 | -6.3255E-02 | 3.2341E-02 | -7.7456E-03 | 7.0213E-04 |
| 14 | -6.6989 | -7.5411E-02 | 2.8305E-02 | -1.1975E-02 | 3.3015E-03 | -7.3105E-04 | 1.024E-04 | -6.7178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.43 | mm | 0.0114 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
