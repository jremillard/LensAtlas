# Camera lens, 8 elements, 11.68 mm, f/1.4

- lens: US10330892B2/example-1
- source: US10330892B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.68
- f_number: 1.4
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and 16
aspheric surfaces. The focal length is 11.68 mm at f/1.4, with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.753 | 1.9 | 1.5443 / 55.86 | element 1, asphere |
| 2 | -44.764 | 0.097 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 6.39 | 0.697 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 4.407 | 1.119 | air | asphere |
| 6 | 14.111 | 1.343 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 66.576 | 1.559 | air | asphere |
| 8 | 73.582 | 1.714 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 67.528 | 0.645 | air | asphere |
| 10 | -21.307 | 1.393 | 1.5443 / 55.86 | element 5, asphere |
| 11 | -5.897 | 0.022 | air | asphere |
| 12 | 12.113 | 1.873 | 1.6503 / 21.54 | element 6, asphere |
| 13 | 8.925 | 0.935 | air | asphere |
| 14 | 10.383 | 0.725 | 1.6503 / 21.54 | element 7, asphere |
| 15 | 5.263 | 0.381 | air | asphere |
| 16 | 5.002 | 0.918 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 4.227 | 0.66 | air | asphere |
| 18 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.072E-04 | -4.305E-05 | 2.86E-06 | -6.362E-08 | 0 | 0 | 0 |
| 2 | 0 | 3.442E-04 | 1.779E-05 | -1.518E-06 | 2.437E-08 | 0 | 0 | 0 |
| 4 | 0 | -6.434E-03 | 4.044E-04 | -2.178E-05 | 4.977E-07 | 0 | 0 | 0 |
| 5 | 0 | -8.339E-03 | 4.662E-04 | -2.978E-05 | 8.28E-07 | -1.185E-08 | 0 | 0 |
| 6 | 0 | -1.196E-03 | -3.742E-05 | 3.49E-06 | -4.032E-07 | 0 | 0 | 0 |
| 7 | 0 | -2.194E-03 | -7.404E-07 | -6.546E-07 | -1.138E-07 | 0 | 0 | 0 |
| 8 | 0 | -2.873E-03 | -1.631E-05 | 2.138E-06 | 0 | 0 | 0 | 0 |
| 9 | 0 | -2.525E-03 | -1.271E-05 | -2.625E-07 | 0 | 0 | 0 | 0 |
| 10 | 0 | -3.847E-04 | 8.615E-05 | -8.016E-06 | 1.611E-07 | 0 | 0 | 0 |
| 11 | -0.4857 | 9.51E-05 | 1.348E-04 | -8.071E-06 | 1.792E-07 | 0 | 0 | 0 |
| 12 | 0 | -1.359E-03 | 2.994E-05 | -1.198E-05 | 8.77E-07 | -2.91E-08 | 3.573E-10 | 0 |
| 13 | 0 | -3.401E-04 | -1.744E-04 | 1.033E-05 | -3.467E-07 | 7.165E-09 | -8.677E-11 | 4.75E-13 |
| 14 | 0 | -4.966E-03 | 6.239E-05 | 4.058E-06 | -1.593E-07 | 2.27E-09 | -1.419E-11 | 2.797E-14 |
| 15 | -6.68 | -3.832E-03 | 1.186E-04 | -2.411E-06 | 4.486E-08 | -4.991E-10 | 1.81E-12 | 0 |
| 16 | -12.15 | -4.134E-03 | 1.323E-04 | -2.545E-06 | 4.418E-08 | -4.917E-10 | 2.044E-12 | 0 |
| 17 | -7.779 | -2.513E-03 | 9.012E-05 | -2.544E-06 | 4.82E-08 | -4.812E-10 | 1.817E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.68 | mm | 0.0467 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1702.49 | mm | 13.6 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.52 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -67.86 | mm | 0.543 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -17.38 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -86.89 | mm | 0.695 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.7 deg | 7.99 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
