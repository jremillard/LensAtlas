# Miniature camera lens, 7 elements, 5.59 mm, f/2.25

- lens: US10324272B2/embodiment-7
- source: US10324272B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: 2.25
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.59 mm at f/2.25, with a half field of 21.7 degrees.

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
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58 | air | stop |
| 2 | 1.67 | 1.037 | 1.544 / 55.9 | element 1, asphere |
| 3 | -186.098 | 0.097 | air | asphere |
| 4 | 10.81 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.563 | 0.27 | air | asphere |
| 6 | 10.819 | 0.477 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.025 | 0.096 | air | asphere |
| 8 | 19.116 | 0.702 | 1.66 / 20.4 | element 4, asphere |
| 9 | 10.177 | 0.098 | air | asphere |
| 10 | 7.956 | 1.153 | 1.514 / 56.8 | element 5, asphere |
| 11 | -34.844 | 0.519 | air | asphere |
| 12 | 53.96 | 0.345 | 1.514 / 56.8 | element 6, asphere |
| 13 | 2.813 | 0.1 | air | asphere |
| 14 | 13.418 | 0.442 | 1.66 / 20.4 | element 7, asphere |
| 15 | 20.782 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.093949 | 8.7527E-03 | -5.3645E-03 | 1.3677E-02 | -9.3524E-03 | 3.4651E-03 | 0 | 0 |
| 3 | -90 | -6.6993E-04 | -1.0546E-03 | 1.9013E-01 | -3.3489E-01 | 2.4123E-01 | -6.6194E-02 | 0 |
| 4 | -75.26 | -1.0114E-01 | 1.9562E-01 | 1.3836E-01 | -5.477E-01 | 4.7389E-01 | -1.4589E-01 | 0 |
| 5 | -6.977 | -6.1932E-02 | 2.944E-01 | -5.5578E-02 | -1.3374E-01 | 8.7398E-02 | 0 | 0 |
| 6 | -48.689 | -4.7422E-02 | 7.4904E-02 | 1.1669E-01 | -2.4026E-01 | 1.5472E-01 | -4.4155E-02 | 0 |
| 7 | 14.97 | -4.0348E-02 | 2.7915E-02 | 6.0246E-02 | -1.3397E-01 | 7.4616E-02 | -1.9277E-02 | 0 |
| 8 | -89.954 | -2.786E-02 | 8.1477E-03 | 3.849E-03 | -3.612E-03 | 2.3558E-04 | 0 | 0 |
| 9 | -90 | -8.5408E-03 | -1.3012E-03 | 3.1147E-04 | 4.5623E-03 | 0 | 0 | 0 |
| 10 | -77.972 | -1.6233E-02 | -1.8593E-03 | 3.7597E-03 | 4.3346E-04 | 6.3928E-05 | 0 | 0 |
| 11 | 89.163 | -4.2063E-02 | 4.7163E-03 | 8.7914E-04 | -1.1836E-04 | 0 | 0 | 0 |
| 12 | 90 | -1.7301E-01 | -3.3749E-02 | 7.9972E-02 | -3.4759E-02 | 3.1569E-03 | 1.5548E-03 | -3.3018E-04 |
| 13 | 0.14674 | -1.8507E-01 | 3.7597E-02 | 3.1839E-02 | -2.7426E-02 | 8.8544E-03 | -1.3751E-03 | 8.5389E-05 |
| 14 | 40.738 | -9.4764E-02 | 9.1506E-02 | -4.9483E-02 | 1.3944E-02 | -2.3335E-03 | 2.2402E-04 | -9.4722E-06 |
| 15 | 62.838 | -7.5949E-02 | 6.5656E-02 | -3.2115E-02 | 8.0834E-03 | -1.1653E-03 | 9.2097E-05 | -3.0527E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.89 | mm | 0.207 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.04 | mm | 0.272 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.73 | mm | 0.102 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 56.04 | mm | 0.448 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
