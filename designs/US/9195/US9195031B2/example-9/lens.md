# Miniature camera lens, 5 elements, 3.41 mm, f/2.24

- lens: US9195031B2/example-9
- source: US9195031B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.24
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.41 mm at f/2.24, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 1.5 | 0.515 | 1.544 / 55.57 | element 1, asphere |
| 3 | -26.135 | 0.048 | air | asphere |
| 4 | 10 | 0.2 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.131 | 0.314 | air | asphere |
| 6 | 16.25 | 0.437 | 1.544 / 55.57 | element 3, asphere |
| 7 | -98 | 0.333 | air | asphere |
| 8 | -3.064 | 0.488 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.976 | 0.386 | air | asphere |
| 10 | 95.749 | 0.351 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.138 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3119 | -1.405E-02 | -8.208E-03 | 7.288E-03 | -1.384E-01 | 3.279E-01 | -4.183E-01 |
| 3 | 0 | -1.796E-01 | 1.022E+00 | -2.948E+00 | 4.43E+00 | -4.534E+00 | 2.218E+00 |
| 4 | 0 | -3.154E-01 | 1.597E+00 | -4.241E+00 | 6.242E+00 | -6.28E+00 | 3.27E+00 |
| 5 | -5.65 | -9.742E-02 | 7.114E-01 | -1.372E+00 | 1.611E+00 | -1.353E+00 | 6.675E-01 |
| 6 | 0 | -1.706E-01 | 9.459E-02 | -6.499E-02 | 2.341E-01 | -1.384E-01 | 0 |
| 7 | 0 | -1.301E-01 | 6.063E-02 | -1.455E-01 | 1.133E-01 | 0 | 0 |
| 8 | 0 | 4.946E-03 | -1.076E-02 | -5.601E-03 | -2.889E-02 | 1.873E-02 | 0 |
| 9 | -3.306 | -9.362E-02 | 8.425E-02 | -3.655E-02 | 2.845E-02 | -1.273E-02 | 1.775E-03 |
| 10 | 0 | -1.456E-01 | 3.393E-02 | 6.7E-03 | -3.665E-03 | 5.251E-04 | -2.553E-05 |
| 11 | -6.148 | -1.121E-01 | 4.744E-02 | -1.622E-02 | 3.475E-03 | -4.245E-04 | 2.249E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.04 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.8 deg | 2.86 | mm | 0.0572 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
