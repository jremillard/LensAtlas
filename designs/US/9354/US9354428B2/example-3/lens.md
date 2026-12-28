# Miniature camera lens, 6 elements, 2.94 mm, f/2.4

- lens: US9354428B2/example-3
- source: US9354428B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.4
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 2.94 mm at f/2.4, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.082 | air | stop |
| 2 | 1.5581 | 0.418 | 1.544 / 55.57 | element 1, asphere |
| 3 | -5.9647 | 0.049 | air | asphere |
| 4 | -11.2988 | 0.2 | 1.614 / 25.58 | element 2, asphere |
| 5 | -50 | 0.102 | air | asphere |
| 6 | -3.4765 | 0.2 | 1.614 / 25.58 | element 3, asphere |
| 7 | 6.8837 | 0.165 | air | asphere |
| 8 | 3.58 | 0.328 | 1.544 / 55.57 | element 4, asphere |
| 9 | -6.9444 | 0.325 | air | asphere |
| 10 | -1.3072 | 0.333 | 1.544 / 55.57 | element 5, asphere |
| 11 | -0.6125 | 0.057 | air | asphere |
| 12 | 12.2624 | 0.416 | 1.535 / 56.16 | element 6, asphere |
| 13 | 0.6558 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.86 | 3.142E-01 | -9.216E-01 | 1.681E+00 | -3.205E+00 | 1.394E+00 | -6.872E-01 |
| 3 | 0 | -1.988E-01 | -1.638E-01 | -9.117E-01 | 3.849E+00 | -9.085E+00 | 7.637E+00 |
| 4 | 0 | -9.778E-02 | -1.167E-01 | 1.251E+00 | -9.532E+00 | 2.101E+01 | -1.454E+01 |
| 5 | 0 | -5.475E-02 | -1.369E-01 | 5.169E-01 | -4.019E+00 | 7.01E+00 | -3.518E+00 |
| 6 | -73.47 | -2.938E-01 | 1.525E-01 | 1.995E+00 | -4.73E+00 | 3.588E+00 | 0 |
| 7 | 67.95 | -1.197E-01 | 3.076E-02 | 7.324E-01 | -6.269E-01 | 3.281E-02 | 0 |
| 8 | 10.73 | -1.825E-01 | 1.625E-01 | -1.066E+00 | 2.551E+00 | -2.834E+00 | 1.195E+00 |
| 9 | 22.88 | -1.005E-01 | 3.445E-03 | 2.671E-02 | 5.356E-02 | 0 | 0 |
| 10 | 0.4859 | 6.456E-02 | 1.066E-01 | 3.521E-02 | 3.895E-02 | 0 | 0 |
| 11 | -3.855 | -1.981E-01 | 5.184E-01 | -7.372E-01 | 6.362E-01 | -2.236E-01 | 1.019E-02 |
| 12 | 0 | -9.632E-02 | -1.085E-01 | 4.16E-02 | 7.583E-03 | 9.526E-03 | -5.265E-03 |
| 13 | -6.579 | -1.318E-01 | 6.941E-02 | -4.066E-02 | 1.521E-02 | -3.155E-03 | 2.675E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.98 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
