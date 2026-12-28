# Miniature camera lens, 6 elements, 5.08 mm, f/2.1

- lens: US10209489B2/example-4
- source: US10209489B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.08 mm at f/2.1, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.839 | 0.64 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -127.657 | 0.033 | air | asphere |
| 3 | 5.757 | 0.219 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.298 | 0.539 | air | asphere |
| 5 | 6.078 | 0.544 | 1.5348 / 55.7 | element 3, asphere |
| 6 | 78.934 | 0.278 | air | asphere |
| 7 | -2.608 | 0.507 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -1.884 | 0.489 | air | asphere |
| 9 | -42.125 | 0.69 | 1.6142 / 25.6 | element 5, asphere |
| 10 | 16.503 | 0.363 | air | asphere |
| 11 | -2.662 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -50.76 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4E-03 | 7.938E-03 | -6.804E-03 | 4.267E-03 | -2.469E-03 | 1.567E-03 | -4.231E-06 |
| 2 | 0 | -4.734E-02 | 2.164E-01 | -3.659E-01 | 3.902E-01 | -2.634E-01 | 1.083E-01 | -2.084E-02 |
| 3 | 0 | -1.466E-01 | 3.357E-01 | -4.45E-01 | 3.714E-01 | -1.627E-01 | 2.868E-02 | -1.474E-03 |
| 4 | 0 | -1.038E-01 | 1.509E-01 | -1.062E-01 | 2.181E-02 | 6.445E-02 | -5.173E-02 | 9.879E-03 |
| 5 | 0 | -5.313E-02 | -6.693E-03 | -2.627E-02 | 5.136E-02 | -4.336E-02 | 2.433E-02 | -6.096E-03 |
| 6 | 0 | -8.286E-02 | 2.978E-03 | -4.978E-02 | -3.344E-03 | 6.654E-02 | -4.47E-02 | 8.645E-03 |
| 7 | 0 | -2.631E-02 | 1.073E-01 | -1.701E-01 | 1.234E-01 | -3.316E-02 | -8.321E-04 | 2.029E-04 |
| 8 | 0 | 2.652E-02 | 8.689E-02 | -4.254E-02 | 1.434E-02 | -4.745E-03 | 7.925E-04 | 3.191E-06 |
| 9 | 0 | -1.111E-01 | 1.029E-01 | -5.581E-02 | 1.17E-02 | 3.931E-04 | -9.049E-04 | 1.654E-04 |
| 10 | 0 | -1.459E-01 | 8.618E-02 | -2.65E-02 | 2.677E-03 | 4.052E-04 | -1.205E-04 | 8.277E-06 |
| 11 | 0 | -6.147E-02 | 3.891E-02 | -7.554E-03 | 7.307E-04 | -1.182E-05 | -6.525E-06 | 6.149E-07 |
| 12 | 0 | 5.838E-03 | -4.954E-03 | 8.023E-04 | -3.274E-05 | -3.526E-06 | 3.254E-07 | -8.081E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.396 | mm | 0.0272 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.108 | mm | 0.0489 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.282 | mm | 0.0983 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.196 | mm | 0.0816 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.22 | mm | 0.154 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.276 | mm | 0.0422 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
