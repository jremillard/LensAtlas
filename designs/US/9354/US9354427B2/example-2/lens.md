# Miniature camera lens, 6 elements, 3.04 mm, f/2.2

- lens: US9354427B2/example-2
- source: US9354427B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.04 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.3712 | 0.423 | 1.544 / 55.57 | element 1, asphere |
| 3 | 49.1997 | 0.06 | air | asphere |
| 4 | 11.0752 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.8771 | 0.173 | air | asphere |
| 6 | 1.8465 | 0.259 | 1.535 / 56.16 | element 3, asphere |
| 7 | 3.0454 | 0.467 | air | asphere |
| 8 | -2.0561 | 0.456 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.6508 | 0.015 | air | asphere |
| 10 | 2.5948 | 0.294 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.7385 | 0.3 | air | asphere |
| 12 | -2.8905 | 0.195 | 1.535 / 56.16 | element 6, asphere |
| 13 | -90 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.591 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.5571 | -4.837E-02 | 4.875E-02 | -6.311E-01 | 8.322E-01 | 9.253E-01 | -2.96E+00 |
| 3 | 0 | -2.804E-01 | 1.987E+00 | -7.92E+00 | 1.78E+01 | -2.56E+01 | 1.558E+01 |
| 4 | 0 | -5.243E-01 | 3.689E+00 | -1.225E+01 | 2.42E+01 | -3.265E+01 | 2.091E+01 |
| 5 | -20.84 | -1.318E-01 | 1.604E+00 | -4.081E+00 | 5.876E+00 | -6.945E+00 | 4.41E+00 |
| 6 | 0 | -4.676E-01 | 4.493E-01 | -6.092E-01 | 1.121E+00 | -8.324E-01 | 0 |
| 7 | 0 | -1.808E-01 | -8.288E-03 | -2.339E-01 | 4.838E-01 | 0 | 0 |
| 8 | 0 | 1.167E-01 | 7.914E-05 | -4.749E-02 | -1.382E-01 | 1.045E-01 | 0 |
| 9 | -4.522 | -2.441E-01 | 3.403E-01 | -1.683E-01 | 9.569E-02 | -6.569E-02 | 1.404E-02 |
| 10 | 0 | -3.291E-01 | 7.882E-02 | 2.119E-02 | -1.331E-02 | 3.003E-03 | -8.969E-04 |
| 11 | -8.535 | -2.069E-01 | 1.02E-01 | -4.357E-02 | 1.414E-02 | -3.037E-03 | 2.777E-04 |
| 12 | 0 | 5.831E-02 | -8.707E-03 | -4.684E-04 | 2.17E-04 | 0 | 0 |
| 13 | 0 | -1.76E-02 | 2.74E-03 | -9.983E-04 | 5.743E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.83 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
