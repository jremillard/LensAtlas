# Miniature camera lens, 6 elements, 5.02 mm, f/2.66

- lens: US10437017B2/embodiment-7
- source: US10437017B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.02
- f_number: 2.66
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The
focal length is 5.02 mm at f/2.66, with a half field of 29.9 degrees.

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
- Half field: 29.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.355 | air | stop |
| 2 | 1.449 | 0.845 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.707 | 0.018 | 1.485 / 53.2 | element 2, asphere |
| 4 | -6.479 | 0.23 | 1.582 / 30.2 | element 3, asphere |
| 5 | 2.709 | 0.366 | air | asphere |
| 6 | -5.798 | 0.43 | 1.671 / 19.5 | element 4, asphere |
| 7 | -6.91 | 0.651 | air | asphere |
| 8 | 2.622 | 0.455 | 1.511 / 56.8 | element 5, asphere |
| 9 | 1.971 | 0.515 | air | asphere |
| 10 | 6.463 | 0.779 | 1.614 / 26 | element 6, asphere |
| 11 | 3.993 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29433 | 1.5106E-02 | 1.547E-02 | -9.4478E-03 | 1.3247E-02 | -2.7672E-03 | 0 | 0 |
| 3 | -90.534 | 9.1438E-02 | 1.5817E-01 | -2.108E-01 | -3.9638E-03 | -8.3343E-02 | 0 | 0 |
| 4 | 23.166 | -3.4179E-02 | 3.4681E-01 | -4.9982E-01 | 4.4478E-01 | -2.4355E-01 | 0 | 0 |
| 5 | -9.4915 | -2.0307E-02 | 3.1663E-01 | -9.8006E-01 | 2.0539E+00 | -2.1975E+00 | 1.004E+00 | 0 |
| 6 | -58.23 | -2.02E-01 | 1.5121E-01 | -2.6808E-01 | 5.461E-01 | -4.7818E-01 | 1.4918E-01 | 0 |
| 7 | 20.493 | -1.4671E-01 | 2.1133E-01 | -2.9743E-01 | 4.0829E-01 | -2.5007E-01 | 6.1296E-02 | 0 |
| 8 | -0.27739 | -2.5816E-01 | 1.1067E-01 | -9.0959E-02 | 6.6713E-02 | -2.6111E-02 | 4.8436E-03 | -2.8553E-04 |
| 9 | -10.645 | -1.1141E-01 | 1.0977E-02 | 5.7477E-03 | -4.7957E-03 | 2.2129E-03 | -5.7293E-04 | 5.4657E-05 |
| 10 | -97.068 | -1.1125E-01 | 4.7821E-02 | -1.4081E-02 | 2.5236E-03 | -1.8077E-04 | -8.2273E-06 | 1.5905E-06 |
| 11 | -39.642 | -6.7669E-02 | 1.459E-02 | 3.2254E-03 | -2.832E-03 | 7.0284E-04 | -8.0431E-05 | 3.6731E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -63.61 | mm | 0.509 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.33 | mm | 0.163 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.34 | mm | 0.155 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
