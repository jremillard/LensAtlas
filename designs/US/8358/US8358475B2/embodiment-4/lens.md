# Miniature camera lens, 4 elements, 4.03 mm, f/2.8

- lens: US8358475B2/embodiment-4
- source: US8358475B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.8
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.03 mm at f/2.8, with a
half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.31897 | 0.383 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.98174 | 0.057 | air | asphere |
| 3 | infinity | 0.023 | air | stop |
| 4 | 2.32757 | 0.276 | 1.544 / 55.9 | element 2, asphere |
| 5 | 6.8748 | 0.971 | air | asphere |
| 6 | -1.29791 | 0.403 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.36433 | 0.393 | air | asphere |
| 8 | 1.48451 | 0.559 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.31066 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.72537 | -4.80075E-02 | -2.35996E-02 | 9.00756E-02 | -2.95967E-01 | 2.95482E-01 | -3.2188E-02 | -1.07695E-01 |
| 2 | 8.40627 | -4.74151E-01 | 1.5257E-01 | 2.28954E-01 | -4.12208E-01 | 1.93594E-01 | -2.8346E-01 | 1.96849E-01 |
| 4 | 6.50721 | -4.64063E-01 | -9.96087E-02 | 5.96683E-01 | -3.8485E-01 | -3.78069E-01 | -5.16978E-01 | 5.99524E-01 |
| 5 | -1 | -5.95479E-02 | -2.79607E-01 | 7.94571E-01 | -1.00587E+00 | 2.94602E-01 | 2.75226E-01 | -2.09722E-01 |
| 6 | -9.42993 | -4.76813E-01 | 5.72409E-01 | -5.72808E-01 | 3.68662E-01 | -6.70848E-02 | 5.10606E-03 | -4.92279E-02 |
| 7 | -0.553369 | -1.5263E-01 | 1.93503E-01 | -1.57333E-01 | 1.11623E-01 | 7.51353E-03 | -4.15997E-02 | 1.21257E-02 |
| 8 | -6.48301 | -8.09597E-02 | 2.9459E-02 | -7.18998E-03 | 6.25853E-04 | -4.29792E-06 | -2.57778E-05 | 5.27492E-06 |
| 9 | -4.35565 | -7.49222E-02 | 2.62365E-02 | -6.85134E-03 | 8.49345E-04 | -1.43454E-05 | -1.13135E-05 | 1.09098E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.93 | mm | 0.127 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.33 | mm | 0.0506 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.05 | mm | 0.344 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 71.3 | mm | 0.57 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
