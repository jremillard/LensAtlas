# Miniature camera lens, 5 elements, 3.64 mm, f/2.47

- lens: US11828910B2/embodiment-7
- source: US11828910B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.47
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
3.64 mm at f/2.47, with a half field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.141 | air | stop |
| 2 | 1.42 | 0.416 | 1.545 / 56.1 | element 1, asphere |
| 3 | 9.61 | 0.111 | air | asphere |
| 4 | 99.01 | 0.234 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.734 | 0.19 | air | asphere |
| 6 | infinity | 0.177 | air |  |
| 7 | -17.018 | 0.356 | 1.566 / 37.4 | element 3, asphere |
| 8 | -60.706 | 0.454 | air | asphere |
| 9 | 3.477 | 0.369 | 1.544 / 56 | element 4, asphere |
| 10 | -4.521 | 0.505 | air | asphere |
| 11 | 5.805 | 0.351 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.13 | 0.541 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.888 | 6.9451E-01 | -2.1969E+00 | 5.5431E+00 | -9.9613E+00 | 9.8979E+00 | -4.28E+00 | 0 |
| 3 | 0 | -2.2308E-01 | 1.6051E-01 | -2.8791E-01 | 1.0032E+00 | -2.2246E+00 | 1.8442E+00 | -5.2699E-01 |
| 4 | 0 | -1.911E-01 | 7.2446E-01 | -6.9733E-01 | 1.1698E+00 | -1.8137E+00 | 9.9249E-01 | 0 |
| 5 | 0 | -5.9421E-02 | 4.5248E-01 | 1.0675E+00 | -5.9106E+00 | 1.3824E+01 | -1.5725E+01 | 6.7721E+00 |
| 7 | 0 | -4.1072E-01 | 2.1702E-01 | 1.2148E-01 | -1.126E+00 | 2.4408E+00 | -1.3402E+00 | 0 |
| 8 | 0 | -4.1751E-01 | 3.4367E-01 | -9.9788E-01 | 2.7336E+00 | -4.5956E+00 | 4.5426E+00 | -2.2692E+00 |
| 9 | 0 | 5.2045E-02 | -1.7935E-01 | 2.074E-01 | -2.125E-01 | 1.4592E-01 | -6.1042E-02 | 1.3822E-02 |
| 10 | -99 | 8.2099E-02 | 5.3603E-03 | -4.2759E-02 | 2.3877E-02 | -6.2962E-03 | 8.4105E-04 | -4.5939E-05 |
| 11 | 0 | -4.9841E-01 | 3.2912E-01 | -7.7961E-02 | -7.0696E-03 | 8.8895E-03 | -2.3669E-03 | 3.2071E-04 |
| 12 | -6.0655 | -2.4432E-01 | 1.8204E-01 | -9.003E-02 | 3.0401E-02 | -6.9349E-03 | 9.9239E-04 | -7.8437E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 4.3416E-01 | 0 |
| 9 | -1.2718E-03 | 0 |
| 10 | 0 | 0 |
| 11 | -2.2795E-05 | 6.7639E-07 |
| 12 | 2.5801E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.44 | mm | 0.0595 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.9 | mm | 0.335 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
