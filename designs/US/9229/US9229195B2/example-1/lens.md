# Miniature camera lens, 5 elements, 2.86 mm, f/2.42

- lens: US9229195B2/example-1
- source: US9229195B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.42
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.86 mm at f/2.42, with a half field of 44.7 degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 5.376 | 0.743 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.264 | 0.026 | air | asphere |
| 4 | 8.22 | 0.28 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.701 | 0.573 | air | asphere |
| 6 | -1.547 | 0.661 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.83 | 0.025 | air | asphere |
| 8 | 6.315 | 0.319 | 1.535 / 56.16 | element 4, asphere |
| 9 | 106.964 | 0.066 | air | asphere |
| 10 | 45.54 | 0.412 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.12 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.637 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.481E-02 | -6.553E-01 | 1.673E+00 | -2.072E+00 | 0 | 0 | 0 |
| 3 | -10.67 | -5.007E-01 | 7.506E-01 | -1.373E+00 | 1.824E+00 | -1.175E+00 | 0 | 0 |
| 4 | 0 | -1.097E-01 | -5.797E-02 | 3.75E-01 | -2.876E-01 | 4.022E-02 | 0 | 0 |
| 5 | -9.535 | 2.929E-03 | 4.613E-02 | -1.081E-01 | 1.273E-01 | -5.342E-02 | -6.225E-03 | 0 |
| 6 | 0.3921 | 6.196E-02 | -8.947E-02 | 4.402E-01 | -1.945E-01 | -2.097E-01 | 2.235E-01 | -6.217E-02 |
| 7 | -4.229 | -5.872E-01 | 9.53E-01 | -1.268E+00 | 1.194E+00 | -5.571E-01 | 9.953E-02 | 0 |
| 8 | 1.637 | -2.174E-01 | 1.351E-01 | -3.458E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -4.283E-02 | 2.51E-02 | -5.584E-03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -3.089E-02 | 3.83E-03 | -2.637E-04 | 0 | 0 | 0 | 0 |
| 11 | -4.975 | -1.263E-01 | 8.044E-02 | -4.52E-02 | 1.792E-02 | -4.491E-03 | 6.06E-04 | -3.31E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
