# Miniature camera lens, 7 elements, 5.79 mm, f/2.2

- lens: US9772475B2/example-3
- source: US9772475B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.79
- f_number: 2.2
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 5.79 mm at f/2.2, with a half field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.165 | 0.393 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -13.697 | 0.064 | air | stop, asphere |
| 3 | -12.318 | 0.25 | 1.6355 / 23.9 | element 2, asphere |
| 4 | -37.287 | 0.027 | air | asphere |
| 5 | 20.086 | 0.576 | 1.5346 / 56.1 | element 3, asphere |
| 6 | -104.86 | 0.93 | air | asphere |
| 7 | -2.544 | 0.337 | 1.6355 / 23.9 | element 4, asphere |
| 8 | -5.479 | 0.04 | air | asphere |
| 9 | 4.743 | 0.773 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 6.006 | 0.178 | air | asphere |
| 11 | 2.656 | 1.18 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 11.041 | 0.842 | air | asphere |
| 13 | 3.699 | 1.231 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 1.881 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.094E-02 | -4.386E-03 | -5.344E-04 | 1.609E-04 | -3.619E-05 | -1.86E-05 | 9.232E-06 |
| 2 | 0 | 2.101E-02 | -4.684E-02 | 2.797E-02 | -8.624E-03 | 1.14E-03 | 3.033E-05 | -1.788E-05 |
| 3 | 0 | 5.345E-02 | -6.616E-02 | 3.609E-02 | -1.125E-02 | 1.945E-03 | -3.35E-05 | -3.693E-05 |
| 4 | 0 | 5.127E-02 | -4.407E-02 | 1.677E-02 | -3.111E-03 | 3.625E-05 | 1.95E-04 | -4.313E-05 |
| 5 | 0 | 1.904E-02 | -1.314E-02 | 7.05E-03 | -1.111E-03 | 7.178E-05 | -2.641E-05 | 4.362E-06 |
| 6 | 0 | -2.231E-02 | 2.784E-03 | 1.788E-03 | -6.986E-04 | 7.193E-05 | 2.267E-06 | -4.848E-07 |
| 7 | 0 | -1.632E-02 | 4.605E-03 | 3.685E-03 | -9.116E-04 | -1.098E-04 | 1.8E-05 | 4.218E-06 |
| 8 | 0 | -3.033E-02 | 8.741E-03 | -6.101E-04 | 3.569E-04 | -1.586E-04 | 8.677E-06 | 2.027E-06 |
| 9 | 0 | -1.129E-02 | 7.423E-04 | -2.441E-05 | -3.801E-06 | -9.774E-06 | 1.742E-06 | -1.832E-07 |
| 10 | 0 | -2.23E-02 | -3.067E-04 | 1.75E-04 | -1.477E-05 | -1.374E-06 | -5.129E-07 | 5.729E-08 |
| 11 | 0 | -2.974E-02 | -1.253E-04 | -1.675E-04 | -3.67E-05 | 4.57E-08 | 4.003E-07 | -3.68E-08 |
| 12 | 0 | 9.254E-03 | -3.571E-03 | 3.443E-04 | -6.766E-06 | -3.424E-07 | -1.826E-08 | 2.515E-09 |
| 13 | 0 | -6.145E-02 | 5.587E-03 | -1.488E-04 | -1.563E-06 | -3.59E-08 | -5.686E-09 | 4.612E-10 |
| 14 | -3.649 | -2.336E-02 | 2.89E-03 | -2.031E-04 | 5.199E-06 | 1.752E-07 | -1.298E-08 | 2.02E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.79 | mm | 0.0232 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.067 | mm | 0.0565 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.059 | mm | 0.232 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.583 | mm | 0.253 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.823 | mm | 0.0626 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 34.776 | mm | 0.278 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.236 | mm | 0.0499 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.377 | mm | 0.075 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 4.71 | mm | 0.0942 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
