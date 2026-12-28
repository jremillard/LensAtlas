# Wide-angle lens, 5 elements, 2.399 mm, f/1.6

- lens: US9448388B2/embodiment-2
- source: US9448388B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.399
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.399 mm at
f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.023187 | air | stop |
| 2 | 2.75623 | 0.336295 | 1.565 / 58 | element 1, asphere |
| 3 | 5.11922 | 0.221815 | air | asphere |
| 4 | 2.49612 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.9503 | 0.085252 | air | asphere |
| 6 | 3.96846 | 0.54386 | 1.565 / 58 | element 3, asphere |
| 7 | -4.55568 | 0.261501 | air | asphere |
| 8 | -1.21688 | 0.630638 | 1.565 / 58 | element 4, asphere |
| 9 | -0.92725 | 0.05 | air | asphere |
| 10 | 1.05879 | 0.470366 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.7337 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.530577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.526236 | -1.52748E-04 | -2.82924E-02 | 7.39354E-03 | -9.40301E-02 | 8.80435E-05 | 3.27915E-07 |
| 3 | -50 | -7.769E-02 | -8.10776E-02 | 3.90879E-02 | -1.96861E-01 | 8.50353E-02 | -2.60667E-07 |
| 4 | -7.140386 | -2.37254E-01 | 8.72894E-02 | -2.52597E-01 | -1.95761E-02 | -5.26989E-08 | 2.04814E-07 |
| 5 | -11.297968 | -9.28523E-02 | -3.24025E-02 | 3.14491E-02 | -5.01982E-02 | 1.738E-02 | 1.03678E-06 |
| 6 | 1.235934 | -1.01158E-01 | -9.1968E-03 | 8.03189E-03 | 1.24352E-01 | -1.82268E-01 | 6.32774E-02 |
| 7 | -42.199952 | -5.19222E-02 | -4.89301E-02 | -1.14816E-02 | 1.21461E-02 | 1.92447E-02 | -1.29619E-02 |
| 8 | -6.814967 | -1.16523E-01 | -3.42403E-04 | -2.59585E-02 | 1.03148E-02 | 3.16319E-02 | -1.42257E-02 |
| 9 | -1.906798 | -7.13085E-02 | -2.14142E-02 | 2.82371E-03 | 1.74342E-03 | 6.99617E-04 | 4.21532E-04 |
| 10 | -3.150943 | -1.07691E-01 | 3.53305E-02 | -1.69048E-02 | -8.97485E-04 | 2.67081E-03 | -7.28291E-04 |
| 11 | -3.120444 | -5.3907E-02 | 5.06056E-03 | 4.13197E-04 | -2.38263E-04 | 8.61673E-06 | 1.70416E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39882 | mm | 0.0096 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.0194 | mm | 0.0802 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.9171 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.83046 | mm | 0.0306 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.84507 | mm | 0.0308 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.5356 | mm | 0.0683 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
