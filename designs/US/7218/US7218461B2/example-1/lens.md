# Miniature camera lens, 3 elements, 3.89 mm, f/3.29

- lens: US7218461B2/example-1
- source: US7218461B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 3.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.89 mm at f/3.29.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.171 | 0.89 | 1.5318 / 56 | element 1, asphere |
| 2 | 2.741 | 0.11 | air | asphere |
| 3 | infinity | 0.52 | air | stop in the patent, stop |
| 4 | -1.222 | 0.95 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.905 | 0.7 | air | 4 in the patent, asphere |
| 6 | -1.132 | 0.82 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -4.865 | 0.428582 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.14588 | 7.6185E-03 | -4.9029E-02 | 9.2173E-02 | 8.99E-03 | -1.6686E-01 | 1.2188E-01 |
| 2 | 8.0669 | -1.0959E-03 | 1.5797E-01 | -7.7762E-01 | 1.3331E+00 | -2.0684E-04 | 0 |
| 4 | 0.80013 | -2.13E-01 | -3.3363E-01 | 6.9469E-01 | -1.1411E+00 | -8.0813E-01 | 0 |
| 5 | -2.1581 | -2.2903E-01 | 9.0246E-02 | -4.752E-02 | 2.7965E-03 | 2.1947E-02 | 0 |
| 6 | -1.2632 | 1.1043E-01 | -1.6395E-02 | 3.7486E-04 | -2.7429E-04 | 7.4365E-05 | 0 |
| 7 | -42.702 | -7.6676E-02 | 2.4897E-02 | -4.5891E-03 | 2.6122E-04 | -2.3638E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.43 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.295 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
