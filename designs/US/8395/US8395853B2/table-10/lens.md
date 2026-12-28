# Miniature camera lens, 5 elements, 2.91 mm, f/2.3

- lens: US8395853B2/table-10
- source: US8395853B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.3
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.3, with a half field of
37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.079129 | 1.047 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.334109 | 3.382 | air | asphere |
| 3 | infinity | 0.128 | air | stop |
| 4 | 48.069221 | 0.735 | 1.53 / 55.8 | element 2, asphere |
| 5 | -4.151257 | 0.42 | air | asphere |
| 6 | 4.21458 | 3.196 | 1.729 / 54.5 | element 3, asphere |
| 7 | -3.48806 | 0.112 | air | asphere |
| 8 | -3.859727 | 0.401 | 1.847 / 23.8 | element 4, asphere |
| 9 | 4.649684 | 0.483 | air | asphere |
| 10 | 2.564791 | 0.958 | 1.53 / 55.8 | element 5, asphere |
| 11 | 64.50927 | 1.2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.68209 | 8.93399E-03 | -1.53209E-03 | 9.62717E-05 | -3.6777E-06 | 0 |
| 2 | -2.15316 | 1.02117E-01 | -2.12956E-02 | 8.2118E-03 | -1.75543E-03 | 6.19459E-05 |
| 4 | 0 | 5.26464E-03 | 1.52809E-03 | -2.35704E-03 | 1.59802E-04 | 0 |
| 5 | -6.07386 | -1.00716E-02 | 5.40596E-04 | -1.6703E-03 | 1.57886E-04 | 0 |
| 6 | -0.80105 | -1.91955E-03 | -8.34906E-04 | -1.65457E-04 | 0 | 0 |
| 7 | -0.00253538 | 1.45083E-04 | 2.76626E-04 | -4.65162E-04 | 7.3612E-05 | 0 |
| 8 | 0.0199546 | 8.8011E-04 | -9.02972E-04 | 3.17479E-04 | -9.35615E-06 | 0 |
| 9 | 0 | -6.07285E-03 | 1.19402E-03 | -2.98351E-04 | 1.00341E-04 | 0 |
| 10 | -7.38713 | 2.33066E-02 | -3.41982E-03 | 5.34943E-04 | -5.71907E-05 | 0 |
| 11 | -1 | 5.22521E-03 | 7.22062E-03 | -1.19653E-03 | 4.26826E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.01 | mm | 0.0401 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
