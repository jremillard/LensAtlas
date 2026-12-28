# Miniature camera lens, 5 elements, 3.05 mm, f/2.35

- lens: US11668898B2/embodiment-3
- source: US11668898B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2.35
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.05 mm at f/2.35, with a half field of 41.9 degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 0.952 | 0.39 | 1.534 / 55.9 | element 1, asphere |
| 3 | 2.432 | 0.17 | air | asphere |
| 4 | -54.178 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | -26.24 | 0.086 | air | asphere |
| 6 | infinity | 0.158 | air |  |
| 7 | -2.59 | 0.346 | 1.705 / 14 | element 3, asphere |
| 8 | -6.427 | 0.238 | air | asphere |
| 9 | 5.951 | 0.516 | 1.534 / 55.9 | element 4, asphere |
| 10 | -4.64 | 0.623 | air | asphere |
| 11 | -42.005 | 0.292 | 1.566 / 37.4 | element 5, asphere |
| 12 | 2.002 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.5325 | 1.3492E+00 | -4.238E+00 | 1.4639E+01 | -3.378E+01 | 4.667E+01 | -2.7687E+01 | 0 |
| 3 | 0 | -2.1158E-03 | 4.5894E-01 | -5.019E+00 | 3.007E+01 | -1.0535E+02 | 1.9698E+02 | -1.5776E+02 |
| 4 | 0 | -8.2518E-02 | 2.7994E-01 | -2.85E+00 | 2.5296E+01 | -1.0401E+02 | 2.1464E+02 | -1.8398E+02 |
| 5 | 0 | -8.2994E-03 | -5.7708E-03 | 4.634E+00 | -3.9303E+01 | 2.855E+02 | -1.3065E+03 | 3.6318E+03 |
| 7 | 0 | -4.7884E-01 | 2.7897E+00 | -3.093E+01 | 2.4892E+02 | -1.2879E+03 | 4.2063E+03 | -8.327E+03 |
| 8 | 0 | -4.9355E-01 | 1.2856E+00 | -4.2851E+00 | 1.4451E+01 | -3.5324E+01 | 5.9352E+01 | -6.339E+01 |
| 9 | 0 | -5.1556E-01 | 7.0077E-01 | -1.706E+00 | 3.4805E+00 | -4.2867E+00 | 3.246E+00 | -1.4959E+00 |
| 10 | 7.4546 | -1.8282E-01 | 1.7329E-01 | -3.5258E-01 | 5.0367E-01 | -2.8252E-01 | -4.4625E-03 | 7.072E-02 |
| 11 | 0 | -4.3284E-01 | 1.8087E-01 | 9.575E-02 | -1.1704E-01 | 4.9665E-02 | -1.1513E-02 | 1.544E-03 |
| 12 | -1.312 | -3.0931E-01 | 1.5489E-01 | -2.9197E-02 | -1.2787E-02 | 1.0094E-02 | -2.9938E-03 | 4.7136E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -5.5692E+03 | 3.7268E+03 |
| 7 | 9.0658E+03 | -4.1457E+03 |
| 8 | 3.7769E+01 | -9.4528E+00 |
| 9 | 3.8281E-01 | -4.1247E-02 |
| 10 | -2.8114E-02 | 3.5565E-03 |
| 11 | -1.1273E-04 | 3.4759E-06 |
| 12 | -3.8772E-05 | 1.3083E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 76.89 | mm | 0.615 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.39 | mm | 0.0511 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
