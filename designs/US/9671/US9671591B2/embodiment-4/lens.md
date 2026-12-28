# Miniature camera lens, 7 elements, 4.65 mm, f/2.08

- lens: US9671591B2/embodiment-4
- source: US9671591B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.08
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.65 mm at f/2.08, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.263 | air | stop |
| 2 | 2.274 | 0.522 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.46 | 0.094 | air | asphere |
| 4 | 11.801 | 0.27 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.357 | 0.103 | air | asphere |
| 6 | 2.083 | 0.334 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.338 | 0.247 | air | asphere |
| 8 | 7.482 | 0.555 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.54 | 0.058 | air | asphere |
| 10 | -11.839 | 0.3 | 1.583 / 30.2 | element 5, asphere |
| 11 | 5.697 | 0.523 | air | asphere |
| 12 | -40.234 | 0.854 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.765 | 0.359 | air | asphere |
| 14 | -17.961 | 0.6 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.483 | 0.6 | air | asphere |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.87323 | -1.1734E-02 | 1.8456E-02 | -1.1939E-02 | -6.7191E-03 | 1.3577E-02 | -5.5323E-03 |
| 3 | -19.13 | -1.0016E-01 | 6.9928E-02 | -1.7926E-02 | -1.0134E-02 | 1.4283E-02 | -8.0878E-03 |
| 4 | 0 | -9.1606E-02 | 9.0852E-02 | -3.6121E-02 | -4.029E-03 | 9.3199E-03 | -5.4479E-03 |
| 5 | -1 | -1.7159E-02 | 3.3351E-02 | -2.573E-02 | 4.1753E-03 | -2.9051E-03 | 1.1446E-03 |
| 6 | -4.1435 | -9.7813E-03 | -1.2657E-02 | -1.0476E-02 | 7.5336E-05 | 0 | 0 |
| 7 | -0.54992 | -4.1397E-02 | 2.1559E-04 | -1.1053E-02 | -1.9925E-04 | 0 | 0 |
| 8 | 3 | -2.0861E-02 | 1.0443E-04 | -1.8913E-03 | -1.7405E-03 | -2.7526E-04 | 4.1054E-04 |
| 9 | -20 | 2.8898E-02 | -5.3809E-02 | 9.7815E-03 | 1.3734E-03 | 1.5088E-04 | 1.8887E-04 |
| 10 | 4.5399 | 8.4936E-02 | -1.1335E-01 | 6.8806E-02 | -2.7897E-02 | 7.9085E-03 | -1.1445E-03 |
| 11 | -1 | -9.3921E-04 | -2.8576E-02 | 2.0885E-02 | -7.5004E-03 | 1.6263E-03 | -1.7572E-04 |
| 12 | -20 | 3.1408E-02 | -2.8355E-03 | -1.6457E-02 | 9.985E-03 | -3.0831E-03 | 3.5973E-04 |
| 13 | -9.2826 | -4.1472E-02 | 7.2284E-02 | -4.7761E-02 | 1.5623E-02 | -2.816E-03 | 2.1718E-04 |
| 14 | -1.1322 | -6.3851E-02 | 2.29E-02 | -9.1577E-03 | 2.0775E-03 | -2.1134E-04 | 7.878E-06 |
| 15 | -6.9816 | -3.498E-02 | 8.7373E-03 | -1.8446E-03 | 2.2861E-04 | -1.5312E-05 | 4.2238E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.87 | mm | 0.063 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.61 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.49 | mm | 0.0199 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
