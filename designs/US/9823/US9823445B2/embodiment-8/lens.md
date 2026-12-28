# Wide-angle lens, 7 elements, 1.4 mm, f/2.6

- lens: US9823445B2/embodiment-8
- source: US9823445B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.6
- half_field_deg: 73
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 1.4 mm at f/2.6, with a half field of 73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 1.541 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.524 | 1.689 | air | asphere |
| 3 | -63.636 | 1.171 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.602 | 1.14 | air | asphere |
| 5 | -1.976 | 0.599 | 1.535 / 55.8 | element 3, asphere |
| 6 | -166.721 | 0.05 | air | asphere |
| 7 | 1.443 | 1.233 | 1.583 / 30.2 | element 4, asphere |
| 8 | -200 | 0.238 | air | asphere |
| 9 | infinity | 0.317 | air | stop |
| 10 | 1.968 | 1.768 | 1.535 / 55.8 | element 5, asphere |
| 11 | -0.622 | 0.01 | 1.514 / 38.8 | element 6, asphere |
| 12 | -0.689 | 1.14 | 1.639 / 23.5 | element 7, asphere |
| 13 | -2.783 | 0.909 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.731 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -23.563 | -4.4389E-07 | 7.7748E-06 | -2.5278E-08 | 0 | 0 |
| 2 | -1.8341 | 2.5198E-04 | 2.2453E-04 | 0 | 0 | 0 |
| 3 | 80.82 | 4.9465E-03 | -9.4229E-05 | 2.4467E-04 | -7.3732E-05 | 0 |
| 4 | -0.3032 | -9.9467E-02 | 5.7424E-02 | -4.8915E-02 | 1.1525E-02 | 0 |
| 5 | -7.9112 | -1.7961E-01 | -4.374E-02 | 9.5966E-02 | -2.6717E-02 | 0 |
| 6 | 88.125 | -1.3223E-01 | 3.2323E-02 | 5.7061E-03 | -2.3354E-03 | 0 |
| 7 | -2.2743 | -5.4753E-02 | 5.4856E-02 | -5.4114E-02 | 2.0294E-02 | 0 |
| 8 | -34.741 | -4.2199E-02 | 4.4315E-02 | -7.5117E-02 | 5.4885E-02 | 0 |
| 10 | -10.47 | 1.1735E-01 | -3.0787E-01 | 5.6642E-01 | -5.2683E-01 | 1.9351E-01 |
| 11 | -1.2262 | 1.1634E+00 | -3.3758E+00 | 4.2768E+00 | -2.5238E+00 | 3.8156E-01 |
| 12 | -0.77229 | 5.5067E-01 | -9.2014E-01 | 1.608E+00 | -1.5256E+00 | 3.5373E-01 |
| 13 | -1.2678 | 4.9056E-02 | 1.8194E-02 | -1.9358E-02 | 4.7792E-04 | 9.7202E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.92 | mm | 0.0634 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
