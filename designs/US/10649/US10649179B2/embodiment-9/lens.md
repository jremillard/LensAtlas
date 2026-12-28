# Wide-angle lens, 6 elements, 1.28 mm, f/2.25

- lens: US10649179B2/embodiment-9
- source: US10649179B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.25
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.28 mm at f/2.25, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.979 | 0.5 | 1.511 / 56.8 | element 1, asphere |
| 2 | 1.255 | 0.674 | air | asphere |
| 3 | infinity | -0.114 | air |  |
| 4 | 1.533 | 0.694 | 1.566 / 37.6 | element 2, asphere |
| 5 | 6.793 | 0.214 | air | asphere |
| 6 | infinity | 0.028 | air | stop |
| 7 | -96.454 | 0.383 | 1.544 / 55.9 | element 3, asphere |
| 8 | -1.517 | 0.103 | air | asphere |
| 9 | 1.926 | 0.612 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.204 | 0.088 | air | asphere |
| 11 | -0.623 | 0.27 | 1.65 / 21.5 | element 5, asphere |
| 12 | -2.407 | 0.17 | air | asphere |
| 13 | 0.879 | 0.643 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.06 | 0.35 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.2161 | 1.0765E-01 | -5.3886E-02 | 1.9212E-02 | -4.2945E-03 | 5.4412E-04 | -2.9473E-05 | 0 |
| 2 | -6.3912 | 3.6234E-01 | -2.4889E-01 | 1.7728E-01 | -1.0074E-01 | 4.0369E-02 | -6.3272E-03 | 0 |
| 4 | -2.9833 | -5.909E-02 | 7.6811E-02 | -1.9567E-01 | 7.9619E-02 | 0 | 0 | 0 |
| 5 | -6.7319 | 1.0696E-01 | 2.6794E-01 | -4.5708E-01 | 7.8463E-01 | -6.862E-01 | 0 | 0 |
| 7 | -1 | -2.1092E-01 | 1.6334E-01 | -9.478E+00 | 3.796E+01 | -9.6128E+01 | 0 | 0 |
| 8 | 0.011464 | -8.3003E-01 | 6.901E-01 | -1.163E-01 | -5.7777E+00 | -2.6224E+00 | 0 | 0 |
| 9 | -1.5363 | -6.722E-01 | 1.1685E+00 | -2.6917E+00 | 7.7096E+00 | -1.4479E+01 | 9.5475E+00 | 0 |
| 10 | -1.112 | 3.5231E-01 | -6.7029E+00 | 3.2244E+01 | -7.3799E+01 | 8.0058E+01 | -3.401E+01 | 0 |
| 11 | -1.0948 | 1.2395E+00 | -5.9912E+00 | 2.6757E+01 | -6.4076E+01 | 6.9828E+01 | -2.8431E+01 | 0 |
| 12 | -4.177 | -4.3881E-01 | 3.96E+00 | -9.022E+00 | 1.0389E+01 | -6.6472E+00 | 2.2493E+00 | -3.1295E-01 |
| 13 | -8.2827 | -5.5554E-01 | 1.057E+00 | -1.6404E+00 | 1.7059E+00 | -1.0822E+00 | 3.7203E-01 | -5.3444E-02 |
| 14 | -6.0488 | -2.1922E-01 | 2.5031E-01 | -2.2128E-01 | 1.2043E-01 | -4.0859E-02 | 7.5289E-03 | -5.5371E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
