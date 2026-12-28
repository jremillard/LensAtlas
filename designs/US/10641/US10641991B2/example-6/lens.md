# Miniature camera lens, 6 elements, 5.38 mm, f/2.3

- lens: US10641991B2/example-6
- source: US10641991B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.3
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.38 mm at f/2.3, with a half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.796 | 0.743 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -237.476 | 0.027 | air | asphere |
| 3 | 4.747 | 0.19 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.168 | 0.528 | air | asphere |
| 5 | -33.836 | 0.558 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -6.563 | 0.24 | air | asphere |
| 7 | -2.281 | 0.362 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -1.964 | 0.538 | air | asphere |
| 9 | 53.877 | 0.626 | 1.6142 / 25.6 | element 5, asphere |
| 10 | -65.583 | 0.3 | air | asphere |
| 11 | -2.467 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -61.28 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.18E-03 | 7.591E-03 | -6.415E-03 | 4.487E-03 | -2.45E-03 | 1.48E-03 | -1.126E-04 |
| 2 | 0 | -5.061E-02 | 2.159E-01 | -3.658E-01 | 3.9E-01 | -2.638E-01 | 1.08E-01 | -2.078E-02 |
| 3 | 0 | -1.493E-01 | 3.344E-01 | -4.461E-01 | 3.709E-01 | -1.63E-01 | 2.84E-02 | -1.681E-03 |
| 4 | 0 | -9.835E-02 | 1.528E-01 | -1.052E-01 | 2.202E-02 | 6.488E-02 | -5.128E-02 | 9.866E-03 |
| 5 | 0 | -4.918E-02 | -7.901E-03 | -2.6E-02 | 5.178E-02 | -4.268E-02 | 2.471E-02 | -6.162E-03 |
| 6 | 0 | -7.796E-02 | 5.121E-03 | -4.928E-02 | -4.239E-03 | 6.589E-02 | -4.497E-02 | 8.526E-03 |
| 7 | 0 | -1.874E-02 | 1.084E-01 | -1.695E-01 | 1.229E-01 | -3.36E-02 | -1.081E-03 | 1.589E-04 |
| 8 | 0 | 1.605E-02 | 8.546E-02 | -4.277E-02 | 1.433E-02 | -4.737E-03 | 8.052E-04 | 1.177E-05 |
| 9 | 0 | -1.26E-01 | 1.032E-01 | -5.536E-02 | 1.18E-02 | 4.057E-04 | -9.07E-04 | 1.638E-04 |
| 10 | 0 | -1.39E-01 | 8.535E-02 | -2.667E-02 | 2.674E-03 | 4.058E-04 | -1.2E-04 | 8.288E-06 |
| 11 | 0 | -5.872E-02 | 3.882E-02 | -7.627E-03 | 7.264E-04 | -1.096E-05 | -6.178E-06 | 7.132E-07 |
| 12 | 0 | -2.133E-03 | -4.516E-03 | 7.911E-04 | -3.611E-05 | -3.464E-06 | 3.381E-07 | -7.83E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0215 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.337 | mm | 0.0267 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.401 | mm | 0.0512 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.117 | mm | 0.121 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.915 | mm | 0.151 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 48.253 | mm | 0.386 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.823 | mm | 0.0386 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
