# Miniature camera lens, 5 elements, 3 mm, f/2.3

- lens: US8395853B2/table-13
- source: US8395853B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.3
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.3, with a half field of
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
| 1 | 2.091918 | 0.685 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.893579 | 1.124 | air | asphere |
| 3 | infinity | 0.076 | air | stop |
| 4 | 16.830887 | 1.1 | 1.678 / 55.2 | element 2, asphere |
| 5 | -4.871057 | 0.101 | air | asphere |
| 6 | 2.454296 | 1.354 | 1.729 / 54.5 | element 3, asphere |
| 7 | -2.977992 | 0.111 | air | asphere |
| 8 | -2.430212 | 0.3 | 1.762 / 26.6 | element 4, asphere |
| 9 | 4.231951 | 0.38 | air | asphere |
| 10 | 2.47735 | 0.81 | 1.53 / 55.8 | element 5, asphere |
| 11 | 87.260035 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.87462 | 1.63453E-02 | -6.47352E-03 | -2.95764E-03 | 5.98237E-04 | 0 |
| 2 | -1.16701 | 1.78358E-01 | 1.75351E-02 | 2.15853E-02 | 1.78723E-02 | -3.57204E-02 |
| 4 | 0 | 4.69817E-02 | 1.08041E-02 | 4.32578E-03 | -4.0188E-03 | 0 |
| 5 | -8.3082 | -6.83777E-03 | 4.73319E-04 | 4.58649E-03 | 2.3805E-03 | 0 |
| 6 | -0.575605 | -7.98962E-04 | 1.38693E-03 | 3.8428E-05 | 0 | 0 |
| 7 | -0.401806 | 1.20292E-03 | 6.26566E-03 | -1.26259E-03 | 6.20772E-04 | 0 |
| 8 | -1.45232 | 7.0022E-03 | -1.17347E-03 | 2.78446E-03 | -7.47638E-05 | 0 |
| 9 | 2.88575 | -2.29118E-03 | 1.5119E-02 | -2.93398E-03 | 3.16798E-04 | 0 |
| 10 | -6.72278 | 3.15169E-02 | -1.08048E-03 | 6.08612E-04 | -3.24022E-05 | 0 |
| 11 | -1 | 5.25561E-02 | 1.6774E-03 | -1.22694E-03 | 3.33238E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.59 | mm | 0.0287 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
