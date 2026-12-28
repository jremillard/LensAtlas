# Miniature camera lens, 7 elements, 4.45 mm, f/2.05

- lens: US10191252B2/embodiment-4
- source: US10191252B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2.05
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, image capturing apparatus and electronic device". It has 7 elements and 12 aspheric
surfaces. The focal length is 4.45 mm at f/2.05, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.403 | air | stop |
| 2 | 1.667 | 0.677 | 1.515 / 56.5 | element 1, asphere |
| 3 | 24.905 | 0.051 | air | asphere |
| 4 | 24.791 | 0.25 | 1.639 / 23.3 | element 2, asphere |
| 5 | 4.951 | 0.369 | air | asphere |
| 6 | -7.963 | 0.519 | 1.559 / 40.4 | element 3, asphere |
| 7 | -1.126 | 0.02 | 1.485 / 53.2 | element 4, asphere |
| 8 | -3.825 | 0.33 | 1.66 / 20.4 | element 5, asphere |
| 9 | -16.71 | 0.616 | air | asphere |
| 10 | 5.851 | 0.67 | 1.544 / 56 | element 6, asphere |
| 11 | -2.954 | 0.35 | air | asphere |
| 12 | -10.255 | 0.35 | 1.544 / 56 | element 7, asphere |
| 13 | 1.539 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.27658 | -1.2352E-02 | 3.5286E-02 | -7.2742E-02 | 6.8468E-02 | -2.6532E-02 | 0 | 0 |
| 3 | -89.884 | -6.1851E-02 | 8.9553E-02 | -3.8325E-02 | -2.422E-02 | 1.7584E-02 | 0 | 0 |
| 4 | -61.014 | -1.0221E-01 | 1.7541E-01 | -1.6932E-01 | 1.2574E-01 | -7.9052E-02 | 3.1403E-02 | 0 |
| 5 | -1 | -5.8484E-02 | 9.5973E-02 | -1.3966E-01 | 1.5509E-01 | -1.1607E-01 | 3.9925E-02 | 0 |
| 6 | -86.758 | -6.7658E-02 | -7.2631E-02 | 5.3803E-02 | -3.0774E-02 | -4.9395E-02 | 4.2008E-02 | 0 |
| 7 | -8.8179 | 4.5789E-01 | -2.7697E-01 | -2.6892E+00 | 7.0061E+00 | -8.1782E+00 | 4.6002E+00 | -9.7228E-01 |
| 8 | -88.038 | -1.7681E-01 | 4.891E-01 | -1.9527E+00 | 3.8324E+00 | -4.0636E+00 | 2.2516E+00 | -5.1442E-01 |
| 9 | -8.8196 | -1.5099E-01 | 1.6741E-01 | -2.3455E-01 | 2.4633E-01 | -1.5182E-01 | 5.0316E-02 | -6.8077E-03 |
| 10 | -52.882 | 2.8535E-02 | -3.868E-02 | 2.0781E-02 | -1.5726E-02 | 5.53E-03 | -8.0039E-04 | 4.0215E-05 |
| 11 | -34.997 | 8.039E-03 | 4.3712E-02 | -4.0323E-02 | 1.3398E-02 | -2.1357E-03 | 1.6372E-04 | -4.8514E-06 |
| 12 | -5.3063 | -1.6384E-01 | 9.1572E-02 | -2.8082E-02 | 5.651E-03 | -7.1927E-04 | 5.1671E-05 | -1.5831E-06 |
| 13 | -8.6899 | -9.5308E-02 | 4.5506E-02 | -1.5936E-02 | 3.6268E-03 | -4.9849E-04 | 3.695E-05 | -1.1186E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.73 | mm | 0.0778 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.59 | mm | 0.0607 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
