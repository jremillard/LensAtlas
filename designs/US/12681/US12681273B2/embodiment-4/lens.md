# Wide-angle lens, 8 elements, 2.61 mm, f/2.25

- lens: US12681273B2/embodiment-4
- source: US12681273B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- f_number: 2.25
- half_field_deg: 75.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 12 aspheric surfaces. The focal length
is 2.61 mm at f/2.25, with a half field of 75.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5637 | 0.65 | 1.772 / 49.6 | element 1 |
| 2 | 2.05 | 1.56 | air |  |
| 3 | -3.2953 | 0.517 | 1.669 / 19.5 | element 2, asphere |
| 4 | -7.5907 | 0.19 | air | asphere |
| 5 | infinity | 0.078 | air |  |
| 6 | -8.0251 | 1.247 | 1.614 / 25.7 | element 3, asphere |
| 7 | -3.4543 | 0.643 | air | asphere |
| 8 | infinity | 0.1 | air | stop |
| 9 | 28.4677 | 1.426 | 1.589 / 61.2 | element 4, asphere |
| 10 | -5.9946 | 0.664 | air | asphere |
| 11 | 3.5453 | 2.42 | 1.544 / 55.9 | element 5, asphere |
| 12 | -2.0892 | 0.029 | 1.485 / 53.2 | element 6, asphere |
| 13 | -3.6604 | 0.5 | 1.669 / 19.5 | element 7, asphere |
| 14 | 6.5501 | 0.15 | air | asphere |
| 15 | infinity | 0.589 | air |  |
| 16 | 4.1259 | 1.497 | 1.544 / 55.9 | element 8, asphere |
| 17 | 19.6448 | 0.14 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 1.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.28987 | 6.714703E-02 | -3.64496E-02 | 1.468172E-02 | -4.341399E-03 | 7.839487E-04 | -6.865577E-05 | 1.537213E-06 |
| 4 | 19.1862 | 1.228193E-01 | -4.632698E-02 | 1.89324E-02 | -3.81683E-03 | 2.317449E-03 | -1.635881E-03 | 4.611544E-04 |
| 6 | -2.6411 | 3.633391E-02 | -3.635793E-02 | 3.90573E-02 | -2.555923E-02 | 1.214427E-02 | -3.61002E-03 | 5.462353E-04 |
| 7 | -6.73936 | -9.103786E-03 | 2.65495E-03 | 3.176694E-03 | -4.391962E-03 | 3.044306E-03 | -1.113878E-03 | 1.629974E-04 |
| 9 | -90 | 1.059834E-02 | -5.148688E-04 | -2.195763E-04 | -1.197162E-04 | 1.004225E-07 | 0 | 0 |
| 10 | 3.0061 | -3.094554E-02 | 1.00127E-02 | -2.892433E-03 | 5.94379E-04 | -7.958156E-05 | 0 | 0 |
| 11 | -8.89545 | -1.13299E-02 | 2.922743E-03 | -3.376437E-03 | 2.362186E-03 | -8.806166E-04 | 1.70075E-04 | -1.397493E-05 |
| 12 | -25.119 | -1.61989E-01 | 2.847211E-01 | -2.98654E-01 | 1.543239E-01 | -4.115537E-02 | 5.362147E-03 | -2.64639E-04 |
| 13 | 1.11039 | -1.069014E-01 | 1.199071E-01 | -9.117666E-02 | 4.004912E-02 | -9.730354E-03 | 1.141477E-03 | -4.542753E-05 |
| 14 | -67.9088 | -2.886517E-02 | 1.183337E-02 | -2.350184E-03 | -1.247953E-04 | 1.24191E-04 | -1.762472E-05 | 8.160036E-07 |
| 16 | -20.0683 | 9.603281E-03 | -1.684868E-02 | 7.17212E-03 | -1.754249E-03 | 2.475825E-04 | -1.830156E-05 | 5.442487E-07 |
| 17 | -0.104025 | 7.863471E-03 | -9.220282E-03 | 2.723077E-03 | -4.732888E-04 | 4.81144E-05 | -2.601004E-06 | 5.673849E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.15 | mm | 0.0732 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.95 | mm | 0.0716 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 9.29 | mm | 0.0743 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
