# Miniature camera lens, 5 elements, 2.79 mm, f/2.3

- lens: US9678306B2/example-5
- source: US9678306B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.3
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.79 mm at f/2.3, with a
half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.083 | air | stop |
| 2 | 1.631 | 0.344 | 1.544 / 55.57 | element 1, asphere |
| 3 | 2.516 | 0.057 | air | asphere |
| 4 | 1.851 | 0.355 | 1.544 / 55.57 | element 2, asphere |
| 5 | -18.415 | 0.06 | air | asphere |
| 6 | -3.56 | 0.19 | 1.614 / 25.58 | element 3, asphere |
| 7 | 8.52 | 0.236 | air | asphere |
| 8 | infinity | 0.228 | 1.544 / 55.57 | asphere |
| 9 | infinity | 0.17 | air | asphere |
| 10 | 100 | 0.472 | 1.544 / 55.57 | element 4, asphere |
| 11 | -0.798 | 0.066 | air | asphere |
| 12 | 97.4943 | 0.416 | 1.535 / 56.16 | element 5, asphere |
| 13 | 0.7102 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.84 | 2.975E-01 | -9.246E-01 | 1.689E+00 | -2.738E+00 | 9.089E-01 | -1.764E-01 |
| 3 | 0 | -3.67E-01 | -5.333E-01 | -8.243E-01 | 4.297E+00 | -8.083E+00 | 6.222E+00 |
| 4 | 0 | -2.176E-01 | -5.778E-01 | 1.199E+00 | -9.094E+00 | 2.071E+01 | -1.542E+01 |
| 5 | 0 | -1.654E-01 | 6.986E-02 | 5.091E-01 | -4.473E+00 | 6.355E+00 | -2.929E+00 |
| 6 | -1.211 | -3.374E-01 | 1.589E-01 | 2.073E+00 | -4.748E+00 | 3.348E+00 | 0 |
| 7 | 100 | -1.004E-01 | -4.343E-02 | 5.764E-01 | -7.692E-01 | 3.433E-01 | 0 |
| 8 | 0 | -1.367E-01 | 1.488E-01 | -1.049E+00 | 2.515E+00 | -2.702E+00 | 1.075E+00 |
| 9 | 0 | -3.587E-01 | 1.214E-01 | 4.48E-02 | 1.02E-01 | 0 | 0 |
| 10 | 0 | -1.444E-01 | -2.202E-02 | 9.519E-02 | -3.684E-02 | 0 | 0 |
| 11 | -5.99 | -1.503E-01 | 4.896E-01 | -7.689E-01 | 6.194E-01 | -2.221E-01 | 2.482E-02 |
| 12 | 0 | -1.959E-01 | -1.731E-02 | 5.261E-02 | -1.485E-03 | 3.141E-04 | -1.925E-03 |
| 13 | -5.659 | -1.73E-01 | 1.001E-01 | -4.696E-02 | 1.435E-02 | -2.552E-03 | 1.897E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.98 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
