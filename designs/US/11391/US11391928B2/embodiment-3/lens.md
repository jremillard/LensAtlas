# Telephoto lens, 6 elements, 28 mm, f/3.1

- lens: US11391928B2/embodiment-3
- source: US11391928B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3.1
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3.1, with a half field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.84 | air |  |
| 2 | 8.92 | 2.717 | 1.544 / 56 | element 1, asphere |
| 3 | -17.41 | 0.093 | air | asphere |
| 4 | 14.909 | 0.877 | 1.679 / 18.4 | element 2, asphere |
| 5 | 10.238 | 0.389 | air | asphere |
| 6 | -47.619 | 0.55 | 1.566 / 37.4 | element 3, asphere |
| 7 | 7.406 | 0.825 | air | asphere |
| 8 | -181.976 | 1.447 | 1.544 / 56 | element 4, asphere |
| 9 | -26.947 | 0.09 | air | asphere |
| 10 | -13.176 | 0.789 | 1.686 / 18.4 | element 5, asphere |
| 11 | -11.894 | -0.09 | air | asphere |
| 12 | infinity | 0.18 | air | stop |
| 13 | 3.687 | 0.853 | 1.544 / 56 | element 6, asphere |
| 14 | 3.679 | 12 | air | asphere |
| 15 | infinity | 0.452 | 1.517 / 64.2 |  |
| 16 | infinity | 6.828 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21146 | 1.5861E-04 | -3.3178E-05 | 3.6133E-06 | -1.7079E-07 | 4.2553E-09 | -3.988E-11 | 0 |
| 3 | -12.314 | 8.2802E-04 | 6.6241E-05 | -1.685E-06 | -2.597E-07 | 2.1873E-08 | -4.7572E-10 | 0 |
| 4 | -2.1808 | -4.3234E-03 | 6.9523E-04 | -7.5005E-05 | 4.6478E-06 | -1.4173E-07 | 1.5997E-09 | 0 |
| 5 | 1.4484 | -6.4637E-03 | 1.4765E-03 | -2.0277E-04 | 1.5604E-05 | -5.8831E-07 | 8.3371E-09 | 0 |
| 6 | -90 | 9.0731E-04 | 7.1517E-04 | -1.0752E-04 | 8.0784E-06 | -2.396E-07 | -1.4531E-09 | 1.3182E-10 |
| 7 | 1.1419 | -9.1597E-04 | 1.1252E-06 | 4.7795E-07 | -1.1164E-07 | -1.4129E-08 | 6.3638E-10 | 0 |
| 8 | -90 | 1.033E-03 | -5.3629E-05 | -1.0553E-06 | 2.0414E-07 | 1.8845E-08 | -6.4735E-10 | 0 |
| 9 | 8.1112 | 5.4197E-04 | 1.2945E-04 | -2.3643E-05 | 3.7623E-06 | -3.5068E-07 | 2.142E-08 | -5.4736E-10 |
| 10 | -90 | 3.1005E-03 | -4.7209E-04 | 7.6273E-05 | -7.2195E-06 | 4.5516E-07 | -1.3074E-08 | 4.2364E-11 |
| 11 | -44.618 | 2.5698E-03 | -6.1359E-04 | 1.2159E-04 | -1.457E-05 | 1.1248E-06 | -4.5444E-08 | 7.047E-10 |
| 13 | -4.1776 | -2.2546E-03 | -4.3075E-04 | 9.1425E-05 | -1.2087E-05 | 1.0213E-06 | -4.8143E-08 | 9.3772E-10 |
| 14 | -4.0866 | -2.6369E-03 | -5.003E-05 | 3.038E-06 | 7.1577E-07 | -1.0215E-07 | 5.2137E-09 | -1.0504E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.26 | mm | 0.0901 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -52.07 | mm | 0.417 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.28 | mm | 0.0902 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 57.99 | mm | 0.464 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 142.51 | mm | 1.14 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 85.3 | mm | 0.682 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.8 deg | 5.42 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
