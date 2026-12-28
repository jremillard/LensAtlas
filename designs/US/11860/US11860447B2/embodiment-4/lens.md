# Camera lens, 5 elements, 10.5 mm, f/2.05

- lens: US11860447B2/embodiment-4
- source: US11860447B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.05
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.5 mm at f/2.05, with a half field of 13.5 degrees.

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
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.256 | air | stop |
| 2 | 2.903 | 2.09 | 1.545 / 56.1 | element 1, asphere |
| 3 | -13.22 | 0.04 | air | asphere |
| 4 | 11.569 | 0.4 | 1.669 / 19.5 | element 2, asphere |
| 5 | 3.935 | 2.777 | air | asphere |
| 6 | -9.162 | 0.3 | 1.544 / 56 | element 3, asphere |
| 7 | 6.219 | 0.002 | air | asphere |
| 8 | infinity | 0.52 | air |  |
| 9 | -14.286 | 0.309 | 1.686 / 18.4 | element 4, asphere |
| 10 | 127.861 | 0.606 | air | asphere |
| 11 | -6.934 | 0.996 | 1.705 / 17 | element 5, asphere |
| 12 | -5.747 | 0.331 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.40186 | 1.3844E-04 | 5.3994E-04 | -2.2139E-04 | 3.5761E-05 | -5.4971E-07 | -4.3147E-07 | 1.4033E-08 |
| 3 | 23.791 | -9.8872E-03 | 8.6828E-03 | -2.4001E-03 | 3.359E-04 | -2.4298E-05 | 7.8204E-07 | 0 |
| 4 | -58.306 | -2.3916E-02 | 8.6894E-03 | 3.1341E-04 | -7.8355E-04 | 1.676E-04 | -1.1107E-05 | 0 |
| 5 | -19.517 | 2.1705E-02 | -2.1483E-02 | 1.7029E-02 | -7.2813E-03 | 1.7485E-03 | -2.1644E-04 | 1.0786E-05 |
| 6 | 26.866 | -2.1245E-02 | -8.5721E-02 | 1.233E-01 | -1.1412E-01 | 6.6576E-02 | -2.2109E-02 | 3.1494E-03 |
| 7 | -42.024 | 3.3502E-03 | -1.0303E-02 | -4.9246E-02 | 6.1019E-02 | -2.9983E-02 | 5.3082E-03 | 0 |
| 9 | 38.776 | -1.7283E-01 | 4.3857E-01 | -6.9245E-01 | 5.2827E-01 | -2.0607E-01 | 3.0033E-02 | 3.5892E-03 |
| 10 | -59 | -1.8102E-01 | 4.1262E-01 | -5.6637E-01 | 4.2527E-01 | -1.8978E-01 | 5.0785E-02 | -7.4947E-03 |
| 11 | -11.533 | -8.5203E-02 | 7.39E-02 | -1.1976E-02 | -2.8655E-02 | 2.4575E-02 | -9.2721E-03 | 1.8819E-03 |
| 12 | -0.083562 | -1.3648E-01 | 1.3691E-01 | -1.2778E-01 | 8.9307E-02 | -4.1219E-02 | 1.1949E-02 | -2.0847E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -1.1262E-03 | 0 |
| 10 | 4.6557E-04 | 0 |
| 11 | -1.997E-04 | 8.7077E-06 |
| 12 | 1.9953E-04 | -8.0358E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.76 | mm | 0.0541 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.71 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 35.35 | mm | 0.283 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
