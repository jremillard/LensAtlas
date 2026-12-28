# Miniature camera lens, 6 elements, 3.01 mm, f/2.5

- lens: US9354428B2/example-2
- source: US9354428B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.5
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.01 mm at f/2.5, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 1.5943 | 0.412 | 1.544 / 55.57 | element 1, asphere |
| 3 | -5.6906 | 0.06 | air | asphere |
| 4 | -10.6023 | 0.261 | 1.614 / 25.58 | element 2, asphere |
| 5 | -13.6178 | 0.084 | air | asphere |
| 6 | -2.929 | 0.19 | 1.614 / 25.58 | element 3, asphere |
| 7 | 6.8139 | 0.161 | air | asphere |
| 8 | 3.9851 | 0.321 | 1.544 / 55.57 | element 4, asphere |
| 9 | -4.6714 | 0.341 | air | asphere |
| 10 | -1.2759 | 0.334 | 1.544 / 55.57 | element 5, asphere |
| 11 | -0.6115 | 0.066 | air | asphere |
| 12 | -74.3815 | 0.416 | 1.535 / 56.16 | element 6, asphere |
| 13 | 0.6866 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.76 | 3.106E-01 | -9.217E-01 | 1.653E+00 | -3.141E+00 | 1.427E+00 | -6.872E-01 |
| 3 | 0 | -1.927E-01 | -1.23E-01 | -7.112E-01 | 3.549E+00 | -1.026E+01 | 8.852E+00 |
| 4 | 0 | -9.717E-02 | -7.448E-02 | 1.374E+00 | -9.45E+00 | 2.066E+01 | -1.709E+01 |
| 5 | 0 | -1.049E-01 | -1.94E-01 | 5.043E-01 | -4.106E+00 | 6.905E+00 | -3.702E+00 |
| 6 | -40.65 | -3.222E-01 | 2.667E-02 | 1.797E+00 | -4.686E+00 | 4.103E+00 | 0 |
| 7 | 70.01 | -1.157E-01 | -9.919E-03 | 7.145E-01 | -6.355E-01 | -4.13E-02 | 0 |
| 8 | 14.69 | -1.686E-01 | 1.895E-01 | -1.084E+00 | 2.567E+00 | -2.807E+00 | 1.114E+00 |
| 9 | -1.05 | -8.18E-02 | 2.017E-02 | 4.304E-02 | 4.389E-02 | 0 | 0 |
| 10 | 0.3782 | 7.826E-02 | 9.192E-02 | 2.117E-02 | 4.23E-02 | 0 | 0 |
| 11 | -3.845 | -2.079E-01 | 5.176E-01 | -7.36E-01 | 6.36E-01 | -2.23E-01 | 1.045E-02 |
| 12 | 0 | -8.998E-02 | -1.059E-01 | 4.358E-02 | 8.555E-03 | 9.935E-03 | -5.867E-03 |
| 13 | -7.174 | -1.38E-01 | 7.649E-02 | -4.315E-02 | 1.518E-02 | -2.963E-03 | 2.386E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.98 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
