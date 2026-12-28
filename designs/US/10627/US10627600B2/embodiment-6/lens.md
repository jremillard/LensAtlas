# Miniature camera lens, 7 elements, 3.78 mm, f/1.6

- lens: US10627600B2/embodiment-6
- source: US10627600B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 1.6
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.78 mm at f/1.6, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop |
| 2 | 1.988 | 0.449 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.626 | 0.335 | air | asphere |
| 4 | 22.755 | 0.371 | 1.544 / 56 | element 2, asphere |
| 5 | -5.503 | 0.01 | air | asphere |
| 6 | 15.707 | 0.176 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.069 | 0.259 | air | asphere |
| 8 | 12.122 | 0.615 | 1.582 / 30.2 | element 4, asphere |
| 9 | -200 | 0.338 | air | asphere |
| 10 | -4.669 | 0.367 | 1.544 / 56 | element 5, asphere |
| 11 | -1.345 | 0.01 | air | asphere |
| 12 | 2.514 | 0.388 | 1.529 / 45.4 | element 6, asphere |
| 13 | 1.581 | 0.797 | air | asphere |
| 14 | 6.442 | 0.25 | 1.529 / 45.4 | element 7, asphere |
| 15 | 1.619 | 0.4 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27907 | 3.5839E-03 | 8.2366E-03 | -6.993E-05 | -5.5345E-05 | 1.6061E-03 | 0 | 0 |
| 3 | -4.0539 | -1.8347E-02 | 4.0647E-03 | 2.4374E-03 | -6.2956E-04 | 0 | 0 | 0 |
| 4 | -99 | -1.2473E-01 | -3.1275E-03 | 2.9069E-02 | -1.5475E-02 | 0 | 0 | 0 |
| 5 | -54.022 | -1.5415E-01 | 2.4223E-02 | 4.5444E-02 | -4.5234E-02 | 1.0699E-02 | 0 | 0 |
| 6 | 44.111 | -5.8483E-02 | -2.6267E-02 | -7.7551E-03 | 6.625E-03 | -4.3391E-03 | 0 | 0 |
| 7 | 0.21739 | -6.2453E-02 | 4.71E-02 | -1.0699E-01 | 9.9089E-02 | -4.1996E-02 | 7.0488E-03 | 0 |
| 8 | 20.804 | -9.3475E-02 | 6.4009E-02 | -3.2459E-02 | 8.8334E-03 | -1.0408E-03 | 1.523E-04 | 0 |
| 9 | 99 | -1.1261E-01 | 6.3883E-02 | -7.6367E-02 | 5.4646E-02 | -2.1374E-02 | 3.3714E-03 | 0 |
| 10 | 1.2695 | -1.182E-01 | 3.0295E-01 | -4.1615E-01 | 3.0108E-01 | -1.1932E-01 | 2.4606E-02 | -2.06E-03 |
| 11 | -1.6605 | 4.551E-02 | 5.5527E-02 | -1.533E-01 | 1.2084E-01 | -4.3176E-02 | 7.1003E-03 | -3.9871E-04 |
| 12 | -38.652 | 2.1726E-01 | -3.0978E-01 | 2.1136E-01 | -9.8874E-02 | 3.0801E-02 | -5.8711E-03 | 5.0342E-04 |
| 13 | -10.806 | 9.5981E-02 | -1.2295E-01 | 6.2058E-02 | -1.8744E-02 | 3.3506E-03 | -3.1894E-04 | 1.2351E-05 |
| 14 | 0.93738 | -2.466E-01 | 8.8154E-02 | -1.4171E-02 | 1.1257E-03 | -3.552E-05 | -2.0743E-07 | 1.7497E-08 |
| 15 | -6.7497 | -1.1707E-01 | 3.7212E-02 | -7.9554E-03 | 1.3491E-03 | -1.679E-04 | 1.2324E-05 | -3.7833E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.18 | mm | 0.0654 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.64 | mm | 0.157 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.4 | mm | 0.0752 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.16 | mm | 0.0333 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
