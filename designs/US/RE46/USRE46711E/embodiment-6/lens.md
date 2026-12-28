# Miniature camera lens, 7 elements, 5.38 mm, f/2.2

- lens: USRE46711E/embodiment-6
- source: USRE46711E
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.2
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.38 mm at f/2.2, with a
half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 2.99997 | 0.606 | 1.544 / 55.9 | element 1, asphere |
| 3 | -67.6126 | 0.072 | air | asphere |
| 4 | 8.5679 | 0.273 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.3617 | 0.509 | air | asphere |
| 6 | -26.0551 | 0.471 | 1.544 / 55.9 | element 3, asphere |
| 7 | 16.2199 | 0.098 | air | asphere |
| 8 | 4.8632 | 0.586 | 1.544 / 55.9 | element 4, asphere |
| 9 | -15.971 | 0.637 | air | asphere |
| 10 | -1.60913 | 0.33 | 1.634 / 23.8 | element 5, asphere |
| 11 | -2.5201 | 0.07 | air | asphere |
| 12 | -25.2863 | 0.823 | 1.535 / 56.3 | element 6, asphere |
| 13 | -1.65335 | 0.051 | air | asphere |
| 14 | 28.2038 | 1.235 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.56475 | 0.9 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.401544 | -1.5644E-03 | -2.89629E-03 | 5.74626E-03 | -9.82788E-03 | 7.50285E-03 | -2.25574E-03 |
| 3 | -50 | -3.80636E-02 | 4.41253E-02 | -2.40812E-02 | -1.13343E-03 | 7.58909E-03 | -3.29879E-03 |
| 4 | -8.42402 | -8.19776E-02 | 6.66015E-02 | -3.05395E-02 | 9.24213E-04 | 5.01905E-03 | -2.22159E-03 |
| 5 | -9.30597 | -4.6855E-02 | 2.79083E-02 | -1.33958E-02 | 3.07751E-03 | -1.11147E-03 | 2.12328E-04 |
| 6 | 3 | -1.2463E-02 | -7.2004E-03 | 6.99479E-04 | -1.24872E-03 | 0 | 0 |
| 7 | -9.69905 | -4.82613E-02 | 3.37685E-03 | -2.79449E-03 | -9.37756E-05 | 0 | 0 |
| 8 | -20 | -2.98065E-02 | -1.29738E-02 | 2.81599E-03 | -6.7244E-04 | -4.96332E-04 | 1.90099E-04 |
| 9 | -3.24011 | -6.80002E-03 | -2.28135E-02 | 3.46632E-03 | 2.15464E-07 | -1.38855E-04 | 4.01335E-05 |
| 10 | -1.08216 | 8.05669E-02 | -8.91292E-02 | 4.20982E-02 | -1.47389E-02 | 3.8192E-03 | -4.44578E-04 |
| 11 | -2.91816 | 2.11134E-02 | -3.01124E-02 | 1.24422E-02 | -3.90392E-03 | 8.23878E-04 | -6.55653E-05 |
| 12 | 5 | -3.12302E-02 | 1.4704E-02 | -4.37468E-03 | 3.12703E-04 | 1.96691E-05 | -9.39014E-07 |
| 13 | -3.91428 | -2.53693E-02 | 1.66451E-03 | 4.26941E-03 | -1.35527E-03 | 1.57833E-04 | -6.65177E-06 |
| 14 | -1 | -4.42218E-02 | 7.06313E-03 | -2.47434E-04 | -2.49118E-05 | -5.34985E-07 | 1.89711E-07 |
| 15 | -5.65225 | -1.83434E-02 | 2.88292E-03 | -3.18087E-04 | 2.05537E-05 | -7.46457E-07 | 1.10386E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0215 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.38 | mm | 0.115 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.3 | mm | 0.146 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.92 | mm | 0.0554 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
