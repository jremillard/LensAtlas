# Miniature camera lens, 6 elements, 5.57 mm, f/2.14

- lens: US10495850B2/embodiment-9
- source: US10495850B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.14
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.57 mm at f/2.14, with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.096 | 2.135 | 1.566 / 37.4 | element 1, asphere |
| 2 | 3.78 | 3.468 | air | asphere |
| 3 | 4.162 | 2.4 | 1.544 / 56 | element 2, asphere |
| 4 | -15.711 | 0.399 | air | asphere |
| 5 | infinity | 0.262 | air | stop |
| 6 | 12.01 | 0.4 | 1.614 / 26 | element 3, asphere |
| 7 | 2.839 | 0.134 | air | asphere |
| 8 | 4.702 | 1.399 | 1.544 / 56 | element 4, asphere |
| 9 | -5.177 | 0.555 | air | asphere |
| 10 | 2.071 | 0.571 | 1.544 / 56 | element 5, asphere |
| 11 | 2.215 | 1.385 | air | asphere |
| 12 | 6.779 | 0.46 | 1.566 / 37.4 | element 6, asphere |
| 13 | 2.474 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.06168 | -2.1279E-04 | -1.9893E-05 | 5.3731E-07 | 0 | 0 | 0 | 0 |
| 2 | 0.0019913 | -1.0463E-03 | -1.2084E-04 | 1.5724E-06 | 0 | 0 | 0 | 0 |
| 3 | -0.64898 | -9.4963E-04 | -1.7063E-04 | 7.1077E-06 | 0 | 0 | 0 | 0 |
| 4 | 12.911 | -2.9219E-03 | 4.605E-05 | 1.7593E-05 | 0 | 0 | 0 | 0 |
| 6 | -16.825 | -4.7132E-02 | 1.0084E-02 | -1.8624E-03 | 0 | 0 | 0 | 0 |
| 7 | -0.83121 | -4.6005E-02 | 1.3027E-02 | -4.7053E-03 | 1.456E-03 | -2.2069E-04 | 0 | 0 |
| 8 | -26.707 | 2.5764E-02 | -1.2785E-02 | 2.9079E-03 | -1.386E-04 | -1.5448E-05 | 0 | 0 |
| 9 | 2.4372 | -3.6315E-02 | 1.6501E-02 | -6.7819E-03 | 2.0158E-03 | -3.7894E-04 | 3.7185E-05 | 0 |
| 10 | -4.7084 | 1.1753E-02 | -7.9879E-03 | 8.3862E-04 | -1.2416E-04 | 2.5668E-06 | 1.5616E-06 | 0 |
| 11 | -1.2763 | -5.0809E-03 | -4.5673E-04 | -1.3838E-03 | 4.9883E-04 | -7.4096E-05 | 5.3822E-06 | -1.6011E-07 |
| 12 | -0.19422 | -1.0371E-01 | 3.3005E-02 | -8.696E-03 | 2.0369E-03 | -3.0677E-04 | 2.4498E-05 | -7.9467E-07 |
| 13 | -9.0369 | -4.7122E-02 | 1.285E-02 | -2.7804E-03 | 4.4328E-04 | -4.5824E-05 | 2.6997E-06 | -6.8478E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.62 | mm | 0.149 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.32 | mm | 0.0506 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.16 | mm | 0.0493 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.77 | mm | 0.0382 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.47 | mm | 0.196 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.16 | mm | 0.0573 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
