# Miniature camera lens, 6 elements, 3.36 mm, f/1.98

- lens: US10241305B2/embodiment-8
- source: US10241305B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 1.98
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.36 mm at f/1.98, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.271 | air | stop |
| 2 | 1.465 | 0.452 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.071 | 0.372 | air | asphere |
| 4 | -109.274 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.058 | 0.076 | air | asphere |
| 6 | 3.177 | 0.541 | 1.544 / 56 | element 3, asphere |
| 7 | 106.234 | 0.116 | air | asphere |
| 8 | -8.284 | 0.496 | 1.66 / 20.4 | element 4, asphere |
| 9 | 2.68 | 0.059 | air | asphere |
| 10 | 1.782 | 0.575 | 1.584 / 28.2 | element 5, asphere |
| 11 | -0.922 | 0.139 | air | asphere |
| 12 | -5.077 | 0.32 | 1.584 / 28.2 | element 6, asphere |
| 13 | 0.864 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28295 | 2.7045E-02 | 6.2663E-04 | 6.0014E-02 | -5.0974E-02 | 3.4921E-03 | -1.6514E-04 | 0 |
| 3 | 5.0277 | -3.5085E-03 | -6.5656E-02 | 1.8814E-01 | -3.4098E-01 | 1.9616E-01 | -6.8723E-02 | 0 |
| 4 | 90 | -2.5054E-01 | 1.1962E-01 | -1.5604E-01 | -1.1718E-02 | 1.694E-01 | -5.8324E-02 | 0 |
| 5 | -49.791 | -2.8095E-01 | 2.0681E-01 | -3.0355E-01 | 3.8775E-01 | -1.3503E-01 | 5.9224E-02 | 0 |
| 6 | -45.735 | -7.0395E-02 | -7.5283E-02 | -7.0107E-02 | 2.4679E-01 | -2.2378E-01 | 8.0566E-02 | 0 |
| 7 | -90 | -2.51E-01 | 6.9791E-02 | -2.1901E-01 | 3.7093E-01 | -2.8652E-01 | 8.5033E-02 | 0 |
| 8 | 21.064 | -3.8406E-01 | 3.2646E-01 | -7.4477E-01 | 1.5573E+00 | -1.6746E+00 | 9.1738E-01 | -2.0276E-01 |
| 9 | -37.015 | -4.168E-01 | 1.5059E-01 | -4.5296E-02 | 1.8699E-01 | -2.2615E-01 | 1.1229E-01 | -2.0194E-02 |
| 10 | -8.2036 | -2.1349E-01 | 3.4767E-01 | -4.2479E-01 | 3.3002E-01 | -2.2144E-01 | 8.9776E-02 | -1.3981E-02 |
| 11 | -7.6246 | -7.6113E-02 | 6.9251E-01 | -9.1271E-01 | 5.3847E-01 | -1.6556E-01 | 2.5992E-02 | -1.6541E-03 |
| 12 | -45.348 | -1.5535E-01 | 3.2728E-02 | 1.6378E-02 | -3.8533E-04 | -3.5799E-03 | 1.0072E-03 | -8.3078E-05 |
| 13 | -7.1991 | -1.4022E-01 | 8.5647E-02 | -4.3376E-02 | 1.5199E-02 | -3.3397E-03 | 4.0192E-04 | -1.988E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.24 | mm | 0.00992 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
