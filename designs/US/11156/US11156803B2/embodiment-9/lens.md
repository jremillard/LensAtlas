# Miniature camera lens, 6 elements, 3.47 mm, f/2.08

- lens: US11156803B2/embodiment-9
- source: US11156803B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.47
- f_number: 2.08
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.47 mm at f/2.08, with a half field of 42.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.305 | air | stop |
| 2 | 1.254 | 0.474 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.065 | 0.048 | air | asphere |
| 4 | 5.509 | 0.226 | 1.669 / 19.4 | element 2, asphere |
| 5 | 2.782 | 0.19 | air | asphere |
| 6 | infinity | 0.055 | air |  |
| 7 | 6.226 | 0.293 | 1.544 / 56 | element 3, asphere |
| 8 | 9.048 | 0.186 | air | asphere |
| 9 | -94.779 | 0.266 | 1.566 / 37.4 | element 4, asphere |
| 10 | 23.372 | 0.288 | air | asphere |
| 11 | 2.59 | 0.426 | 1.544 / 56 | element 5, asphere |
| 12 | -12.615 | 0.567 | air | asphere |
| 13 | -2.49 | 0.391 | 1.534 / 55.9 | element 6, asphere |
| 14 | 2.634 | 0.101 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.40467 | -4.0169E-02 | 8.0524E-02 | -3.0338E-01 | 2.8208E-01 | 6.1479E-02 | -2.9815E-01 | 0 |
| 3 | -9.1208 | -2.6147E-01 | 4.2838E-01 | -5.4346E-02 | -3.8593E-01 | 1.1707E-01 | 0 | 0 |
| 4 | -99 | -2.4303E-01 | 5.985E-01 | 1.5328E-01 | -1.6015E+00 | 1.9932E+00 | -8.7205E-01 | 0 |
| 5 | -10.16 | -5.355E-02 | 5.536E-01 | -4.0867E-01 | -1.5659E-01 | 7.0124E-01 | 0 | 0 |
| 7 | 35.467 | -2.5341E-01 | 3.9503E-01 | -2.2811E+00 | 6.5663E+00 | -1.0411E+01 | 6.7743E+00 | 0 |
| 8 | 62.071 | -2.2596E-01 | 2.9454E-01 | -1.5254E+00 | 4.3267E+00 | -9.6677E+00 | 1.4182E+01 | -1.2065E+01 |
| 9 | 99 | -3.6566E-01 | 9.3439E-01 | -2.6984E+00 | 5.9132E+00 | -9.1264E+00 | 8.6113E+00 | -4.3136E+00 |
| 10 | -95.657 | -4.3806E-01 | 5.0954E-01 | -3.3793E-02 | -1.2894E+00 | 2.6992E+00 | -2.6247E+00 | 1.3607E+00 |
| 11 | -20.575 | -7.0881E-02 | -1.5313E-01 | 2.7863E-01 | -2.6002E-01 | 5.7883E-02 | 6.7139E-02 | -4.9032E-02 |
| 12 | 19.758 | 3.5849E-02 | -2.2452E-01 | 3.9083E-01 | -4.0318E-01 | 2.4649E-01 | -8.9347E-02 | 1.8783E-02 |
| 13 | -2.1497 | -3.5583E-01 | 3.8092E-01 | -2.2994E-01 | 9.9757E-02 | -3.0742E-02 | 6.3727E-03 | -8.3301E-04 |
| 14 | -33.287 | -2.0533E-01 | 1.7595E-01 | -9.8054E-02 | 3.4677E-02 | -7.8067E-03 | 1.0725E-03 | -8.0974E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 4.6636E+00 | 0 |
| 9 | 8.704E-01 | 0 |
| 10 | -3.6448E-01 | 3.9771E-02 |
| 11 | 1.2365E-02 | -1.1159E-03 |
| 12 | -2.1018E-03 | 9.5942E-05 |
| 13 | 6.1688E-05 | -1.9695E-06 |
| 14 | 2.5531E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.69 | mm | 0.0695 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.41 | mm | 0.283 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.09 | mm | 0.265 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.99 | mm | 0.0319 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
