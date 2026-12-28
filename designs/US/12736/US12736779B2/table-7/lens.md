# Wide-angle lens, 8 elements, 6.258 mm

- lens: US12736779B2/table-7
- source: US12736779B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.258
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.258 mm, with a half field of 50
degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.532 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 4.794 | 2.703 | air |  |
| 3 | 137.239 | 3 | 1.6561 / 21.24 | element 2, asphere |
| 4 | -10.319 | 0.177 | air | asphere |
| 5 | infinity | 1.597 | air | stop |
| 6 | 21.054 | 2.982 | 1.7421 / 49.25 | element 3, asphere |
| 7 | -7.139 | 0.106 | air | asphere |
| 8 | -10.458 | 1.026 | 1.6561 / 21.24 | element 4, asphere |
| 9 | 23.742 | 0.183 | air | asphere |
| 10 | -31.23 | 2.999 | 1.5365 / 56.5 | element 5, asphere |
| 11 | -6.416 | 0.112 | air | asphere |
| 12 | 9.359 | 1.69 | 1.6561 / 21.24 | element 6, asphere |
| 13 | 5.027 | 1.7 | air | asphere |
| 14 | 39.467 | 2.805 | 1.5365 / 56.5 | element 7, asphere |
| 15 | -9.588 | 0.404 | air | asphere |
| 16 | 84.788 | 2.44 | 1.5365 / 56.5 | element 8, asphere |
| 17 | 26.48 | 0.8 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.17 |  |
| 19 | infinity | 2.9 | air |  |
| 20 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.574E-05 | 5.111E-06 | 1.085E-06 | -3.529E-08 |
| 4 | 0 | 2.083E-05 | 1.313E-05 | 1.483E-07 | -2.221E-08 |
| 6 | 0 | -5.236E-04 | 2.15E-05 | -1.803E-07 | -2.478E-11 |
| 7 | 0 | 1.183E-03 | -5.738E-05 | 2.133E-06 | -2.13E-08 |
| 8 | 0 | 8.201E-04 | -9.022E-05 | 4.274E-06 | -1.15E-07 |
| 9 | 0 | 1.375E-03 | -7.995E-05 | 1.631E-06 | -1.56E-08 |
| 10 | 0 | 4.723E-03 | -1.881E-04 | 3.998E-06 | -1.869E-08 |
| 11 | 0 | 2.384E-03 | -2.131E-05 | -3.727E-07 | 4.389E-08 |
| 12 | 0 | -4.435E-03 | 1.988E-04 | -3.476E-06 | 5.179E-09 |
| 13 | 0 | -6.455E-03 | 3.205E-04 | -1.609E-05 | 6.484E-07 |
| 14 | 0 | 2.571E-03 | -1.648E-04 | 6.785E-06 | -1.1E-07 |
| 15 | 0 | 1.865E-03 | 8.296E-06 | 2.244E-07 | -4.209E-08 |
| 16 | 0 | -9.011E-04 | 8.901E-05 | -1.921E-06 | -7.474E-09 |
| 17 | 0 | -1.776E-03 | 7.708E-05 | -1.912E-06 | 1.1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2575 | mm | 0.025 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.7046 | mm | 0.0456 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.7467 | mm | 0.118 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.523 | mm | 0.0602 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.9355 | mm | 0.0875 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.4417 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.5792 | mm | 0.157 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.6713 | mm | 0.117 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -72.8362 | mm | 0.583 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
