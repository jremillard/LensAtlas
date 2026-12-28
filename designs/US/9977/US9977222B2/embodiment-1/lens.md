# Miniature camera lens, 6 elements, 4.15 mm, f/2.15

- lens: US9977222B2/embodiment-1
- source: US9977222B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.15 mm at f/2.15, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.297 | air | stop |
| 2 | 1.547 | 0.639 | 1.544 / 56 | element 1, asphere |
| 3 | 150.034 | 0.054 | air | asphere |
| 4 | -49.473 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 3.218 | 0.276 | air | asphere |
| 6 | 4.401 | 0.284 | 1.544 / 56 | element 3, asphere |
| 7 | 10.653 | 0.3 | air | asphere |
| 8 | -8.774 | 0.365 | 1.66 / 20.4 | element 4, asphere |
| 9 | -10.55 | 0.277 | air | asphere |
| 10 | 3.821 | 0.385 | 1.614 / 25.6 | element 5, asphere |
| 11 | 2.78 | 0.244 | air | asphere |
| 12 | 2.17 | 0.73 | 1.544 / 56 | element 6, asphere |
| 13 | 1.7 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.46281 | 1.0443E-02 | -5.9812E-03 | 5.1537E-02 | -1.6489E-01 | 1.9708E-01 | -1.0501E-01 | 0 |
| 3 | 90 | -2.0332E-01 | 6.6843E-01 | -1.3088E+00 | 1.4768E+00 | -9.9013E-01 | 2.7787E-01 | 0 |
| 4 | 90 | -2.9451E-01 | 1.1931E+00 | -2.5093E+00 | 3.2338E+00 | -2.3337E+00 | 7.0689E-01 | 0 |
| 5 | -1.6161 | -1.6467E-01 | 6.7837E-01 | -1.3303E+00 | 1.5945E+00 | -8.7008E-01 | 1.5302E-01 | 0 |
| 6 | -87.911 | -2.7214E-02 | -2.111E-01 | 5.1203E-01 | -1.0856E+00 | 1.3468E+00 | -5.6061E-01 | 0 |
| 7 | -62.534 | -7.7449E-02 | -1.4968E-02 | -2.8738E-02 | 6.5468E-04 | 1.0144E-02 | 1.7191E-01 | -1.0605E-01 |
| 8 | -38.134 | -2.7045E-02 | -5.7465E-02 | 1.5178E-01 | -2.9625E-01 | 2.7883E-01 | -9.2313E-02 | 0 |
| 9 | -6.6641 | 8.4222E-03 | -2.4446E-01 | 5.1653E-01 | -6.2308E-01 | 4.4498E-01 | -1.6558E-01 | 2.4473E-02 |
| 10 | 2.7858 | 4.2132E-02 | -3.044E-01 | 3.5566E-01 | -2.7949E-01 | 1.2928E-01 | -3.1635E-02 | 3.243E-03 |
| 11 | -9.0219 | -2.2641E-02 | -4.4043E-02 | 3.2887E-02 | -1.897E-02 | 7.4394E-03 | -1.5164E-03 | 1.1768E-04 |
| 12 | -10.4 | -2.2979E-01 | 1.1504E-01 | -5.13E-02 | 2.1954E-02 | -6.0506E-03 | 8.6719E-04 | -4.9399E-05 |
| 13 | -0.96167 | -2.3964E-01 | 1.2184E-01 | -5.277E-02 | 1.5505E-02 | -2.7765E-03 | 2.6911E-04 | -1.0687E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.57 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -85.99 | mm | 0.688 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.33 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -31.77 | mm | 0.254 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
