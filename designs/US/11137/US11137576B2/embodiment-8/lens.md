# Wide-angle lens, 8 elements, 0.95 mm, f/1.45

- lens: US11137576B2/embodiment-8
- source: US11137576B2
- example: Embodiment 8, TABLE-US-00035 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 1.45
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 8 elements and 14 aspheric surfaces. The
focal length is 0.95 mm at f/1.45, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.13 | 0.729 | 1.639 / 55.4 | element 1 |
| 2 | 1.425 | 1.485 | air |  |
| 3 | -1.628 | 1.083 | 1.544 / 56 | element 2, asphere |
| 4 | -1.377 | 0.03 | air | asphere |
| 5 | 1.633 | 0.489 | 1.534 / 55.9 | element 3, asphere |
| 6 | 4.683 | 0.111 | air | asphere |
| 7 | infinity | 0.367 | air | stop |
| 8 | 1.519 | 0.595 | 1.544 / 56 | element 4, asphere |
| 9 | -1.996 | 0.072 | air | asphere |
| 10 | -0.81 | 0.18 | 1.68 / 18.4 | element 5, asphere |
| 11 | -3.727 | 0.03 | air | asphere |
| 12 | 1.449 | 0.231 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.598 | 0.076 | air | asphere |
| 14 | -5.535 | 0.181 | 1.56 / 45 | element 7, asphere |
| 15 | -0.875 | 0.02 | air | asphere |
| 16 | 0.732 | 0.15 | 1.544 / 56 | element 8, asphere |
| 17 | 0.494 | 0.25 | air | asphere |
| 18 | infinity | 0.11 | 1.517 / 64.2 |  |
| 19 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.1925 | -2.1782E-02 | 5.1222E-02 | -1.5761E-02 | 6.8973E-04 | 0 |
| 4 | 0.21273 | 2.4026E-01 | -6.5372E-02 | 9.5928E-02 | -1.7566E-02 | 0 |
| 5 | 0.82005 | -5.3729E-02 | -1.2997E-02 | 2.7813E-03 | 0 | 0 |
| 6 | 24.097 | -4.7721E-01 | 4.183E-01 | -2.1668E-01 | 0 | 0 |
| 8 | -3.3967 | -1.1363E-01 | 1.1522E-01 | -4.0646E-01 | 2.5485E-01 | 0 |
| 9 | -0.35016 | -4.2213E-01 | 2.6418E-01 | 1.8494E+00 | -4.3996E+00 | 2.7247E+00 |
| 10 | -5.8011 | 4.5642E-02 | -1.42E+00 | 6.0423E+00 | -9.6939E+00 | 5.2261E+00 |
| 11 | 0.91403 | 1.1097E+00 | -4.0686E+00 | 9.2467E+00 | -9.5919E+00 | 3.4515E+00 |
| 12 | -9.0586 | -2.9029E-01 | -1.5437E+00 | 5.4341E+00 | -4.897E+00 | 1.067E+00 |
| 13 | -0.5793 | 4.6702E-01 | -5.4565E+00 | 1.0418E+01 | -7.5673E+00 | 1.8108E+00 |
| 14 | -90 | 2.2348E+00 | -9.7452E+00 | 1.7219E+01 | -1.3982E+01 | 4.2711E+00 |
| 15 | -13.152 | 3.3419E-01 | -1.8578E+00 | 4.9088E+00 | -4.7815E+00 | 1.6137E+00 |
| 16 | -2.993 | -1.6458E+00 | 2.8189E+00 | -2.282E+00 | 8.9995E-01 | -1.3697E-01 |
| 17 | -4.7993 | -7.0924E-01 | 9.3338E-01 | -6.1893E-01 | 1.9918E-01 | -2.8156E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00035 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00035 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.51 | mm | 0.0521 | printed | TABLE-US-00035 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00035 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00035 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00035 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.93 | mm | 0.151 | printed | TABLE-US-00035 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00035 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00035 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.35 | mm | 0.027 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: image height.
