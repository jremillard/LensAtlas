# Wide-angle lens, 6 elements, 1.99 mm, f/2.35

- lens: US11106012B2/embodiment-5
- source: US11106012B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2.35
- half_field_deg: 60.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
1.99 mm at f/2.35, with a half field of 60.4 degrees.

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
- Half field: 60.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.836 | 0.398 | 1.6 / 60 | element 1, asphere |
| 2 | -2.317 | 0.148 | air | asphere |
| 3 | 1.561 | 0.278 | 1.653 / 22.7 | element 2, asphere |
| 4 | 1.381 | 0.349 | air | asphere |
| 5 | infinity | 0.071 | air | stop |
| 6 | 5.072 | 0.637 | 1.605 / 43.7 | element 3, asphere |
| 7 | -1.644 | -0.07 | air | asphere |
| 8 | infinity | 0.382 | air |  |
| 9 | -4.79 | 0.28 | 1.767 / 17.7 | element 4, asphere |
| 10 | 5.514 | 0.111 | air | asphere |
| 11 | -2.566 | 0.84 | 1.6 / 60 | element 5, asphere |
| 12 | -0.704 | 0.03 | air | asphere |
| 13 | 1.349 | 0.35 | 1.6 / 60 | element 6, asphere |
| 14 | 0.635 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.482 | 6.6175E-02 | -4.9954E-03 | -4.9673E-03 | 2.5917E-03 | -5.7106E-04 | 4.5015E-05 | 0 |
| 2 | -55.902 | 6.6944E-02 | 7.8617E-02 | -8.4822E-02 | 3.1727E-02 | -5.5874E-03 | 3.921E-04 | 0 |
| 3 | 0.13607 | 4.9119E-02 | -5.7873E-01 | 3.0726E+00 | -6.4079E+00 | 5.8099E+00 | -1.9846E+00 | 0 |
| 4 | 0.81099 | -9.5955E-02 | 1.606E-01 | 5.1412E+00 | -2.431E+01 | 4.3825E+01 | -2.668E+01 | 0 |
| 6 | -42.853 | 3.5967E-02 | -2.6116E-01 | 2.1296E+00 | -1.2428E+01 | 3.2325E+01 | -3.2907E+01 | 0 |
| 7 | -0.29508 | -1.9165E-01 | 2.4083E-01 | -7.6696E-01 | 1.1209E+00 | -1.4061E+00 | 4.5552E-01 | 0 |
| 9 | 13.107 | -6.1539E-01 | 3.1332E-01 | 2.3062E+00 | -7.9566E+00 | 1.2953E+01 | -1.1336E+01 | 4.0177E+00 |
| 10 | -66.079 | -4.1615E-01 | 5.2004E-01 | -2.7208E-01 | -3.6612E-02 | 1.7669E-01 | -1.2803E-01 | 3.0996E-02 |
| 11 | -10.821 | 5.1781E-02 | -1.4401E-01 | 2.312E-01 | -1.7934E-01 | 9.3067E-02 | -3.5239E-02 | 5.9258E-03 |
| 12 | -4.0062 | -4.6117E-01 | 6.7457E-01 | -6.3875E-01 | 4.0498E-01 | -1.3842E-01 | 2.1087E-02 | -8.894E-04 |
| 13 | -4.18 | -2.7915E-01 | 1.9011E-01 | -8.4581E-02 | 2.3332E-02 | -3.7431E-03 | 3.2044E-04 | -1.1347E-05 |
| 14 | -4.0965 | -1.702E-01 | 9.5565E-02 | -3.5007E-02 | 7.7717E-03 | -1.0148E-03 | 7.0776E-05 | -1.9879E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.42 | mm | 0.171 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -46.9 | mm | 0.375 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
