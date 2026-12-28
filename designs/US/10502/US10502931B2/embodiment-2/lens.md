# Miniature camera lens, 7 elements, 3.66 mm, f/2

- lens: US10502931B2/embodiment-2
- source: US10502931B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 3.66 mm at f/2, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.437 | 0.186 | 1.584 / 28.2 | element 1, asphere |
| 2 | 11.79 | 0.218 | air | asphere |
| 3 | 3.027 | 0.3 | 1.584 / 28.2 | element 2, asphere |
| 4 | 2.827 | 0.168 | air | asphere |
| 5 | infinity | 0.068 | air | stop |
| 6 | 2.405 | 0.616 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.373 | 0.078 | air | asphere |
| 8 | -14.31 | 0.339 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.13 | 0.363 | air | asphere |
| 10 | -156.68 | 0.386 | 1.66 / 20.3 | element 5, asphere |
| 11 | -319.016 | 0.312 | air | asphere |
| 12 | -7.608 | 0.801 | 1.544 / 55.9 | element 6, asphere |
| 13 | -0.929 | 0.05 | air | asphere |
| 14 | 2.962 | 0.497 | 1.559 / 40.4 | element 7, asphere |
| 15 | 0.746 | 0.6 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.301 | -1.2625E-03 | -1.3257E-03 | -1.7075E-03 | -3.8281E-05 | 0 | 0 |
| 2 | -74.419 | 3.1869E-03 | -5.8329E-03 | -1.021E-03 | 1.3607E-04 | 0 | 0 |
| 3 | -1.3444 | -4.7749E-02 | -2.8586E-03 | -7.6619E-03 | 9.3912E-03 | 0 | 0 |
| 4 | -1.3416 | -9.27E-02 | -1.4777E-02 | 1.0399E-02 | 1.0911E-02 | 0 | 0 |
| 6 | -8.3459 | 1.4634E-02 | -7.2348E-02 | -2.4538E-02 | 1.9141E-02 | 0 | 0 |
| 7 | -47.446 | -6.2065E-03 | -2.1071E-01 | 1.691E-01 | -5.162E-02 | 0 | 0 |
| 8 | 87.172 | 1.2958E-01 | -4.0875E-01 | 4.6213E-01 | -2.2474E-01 | 4.0713E-02 | 0 |
| 9 | 3.9644 | -2.3273E-02 | -1.0367E-01 | 1.0652E-01 | -6.3593E-02 | 1.1091E-02 | 0 |
| 10 | -90 | -4.4183E-02 | -2.5946E-02 | -6.254E-03 | 1.3063E-02 | -3.2707E-03 | 0 |
| 11 | -45.886 | -6.6152E-02 | 2.9756E-02 | -1.806E-02 | -1.3925E-02 | 2.1096E-02 | -5.3817E-03 |
| 12 | 14.223 | -1.9992E-02 | 2.1452E-02 | -1.49E-02 | 1.1667E-02 | -3.0262E-03 | 1.0081E-04 |
| 13 | -5.4978 | -1.8609E-01 | 2.1418E-01 | -1.7479E-01 | 9.2782E-02 | -2.4229E-02 | 2.3682E-03 |
| 14 | -0.17165 | -1.7866E-01 | 7.4889E-02 | -2.3938E-02 | 5.5022E-03 | -7.2715E-04 | 3.9002E-05 |
| 15 | -4.3428 | -6.9293E-02 | 2.3382E-02 | -5.5974E-03 | 7.3493E-04 | -4.5609E-05 | 8.0073E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 148.17 | mm | 1.19 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -164.37 | mm | 1.31 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -466.75 | mm | 3.73 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
