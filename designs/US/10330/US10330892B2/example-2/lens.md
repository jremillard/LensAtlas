# Miniature camera lens, 8 elements, 7.75 mm, f/1.6

- lens: US10330892B2/example-2
- source: US10330892B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.75
- f_number: 1.6
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and
16 aspheric surfaces. The focal length is 7.75 mm at f/1.6, with a half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.183 | 1.15 | 1.5443 / 55.86 | element 1, asphere |
| 2 | -25.354 | 0 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 3.355 | 0.3 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 2.365 | 0.711 | air | asphere |
| 6 | -26.314 | 0.682 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -7.335 | 0.05 | air | asphere |
| 8 | 6.662 | 0.525 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 5.296 | 0.458 | air | asphere |
| 10 | 253.193 | 0.539 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -111.646 | 0.483 | air | asphere |
| 12 | -7.804 | 0.6 | 1.5443 / 55.86 | element 6, asphere |
| 13 | -3.067 | 0.1 | air | asphere |
| 14 | -10.03 | 1.378 | 1.6503 / 21.54 | element 7, asphere |
| 15 | -16.894 | 0.506 | air | asphere |
| 16 | 23.658 | 0.6 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 2.901 | 0.34 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.793E-04 | -1.165E-03 | 2.353E-04 | -2.895E-05 | 0 | 0 | 0 |
| 2 | 0 | 2.599E-03 | 1.321E-04 | -1.247E-04 | 3.136E-06 | 0 | 0 | 0 |
| 4 | 0 | -4.097E-02 | 1.088E-02 | -2.047E-03 | 1.494E-04 | 0 | 0 | 0 |
| 5 | 0 | -5.283E-02 | 1.271E-02 | -3.129E-03 | 4.074E-04 | -3.393E-05 | 0 | 0 |
| 6 | 0 | 7.952E-03 | -1.637E-03 | 6.994E-04 | -8.636E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.583E-03 | 3.089E-04 | 2.398E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -2.056E-02 | -9.921E-04 | 1.162E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.496E-02 | -1.479E-03 | -6.081E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -1.407E-02 | 2.758E-03 | -8.92E-04 | 7.522E-05 | 0 | 0 | 0 |
| 11 | 0 | -1.929E-02 | -3.824E-04 | 1.511E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.121E-02 | -6.418E-04 | -2.679E-05 | 0 | 0 | 0 | 0 |
| 13 | -1.747 | 2.214E-03 | 1.127E-03 | -6.564E-04 | 6.646E-05 | 0 | 0 | 0 |
| 14 | 0 | 5.277E-03 | 4.946E-04 | -1.233E-03 | 2.977E-04 | -3.55E-05 | 1.58E-06 | 0 |
| 15 | 0 | 1.003E-02 | -4.494E-03 | 9.01E-04 | -1.145E-04 | 8.797E-06 | -3.79E-07 | 7.107E-09 |
| 16 | 0 | -3.113E-02 | 1.036E-03 | 3.938E-04 | -5.178E-05 | 2.672E-06 | -5.858E-08 | 3.59E-10 |
| 17 | -6.553 | -2.25E-02 | 2.651E-03 | -2.41E-04 | 1.448E-05 | -4.749E-07 | 6.35E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.75 | mm | 0.031 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -55.78 | mm | 0.446 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 144.95 | mm | 1.16 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.89 | mm | 0.0711 | printed | TABLE-US-00002 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -41.22 | mm | 0.33 | printed | TABLE-US-00002 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.0 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
