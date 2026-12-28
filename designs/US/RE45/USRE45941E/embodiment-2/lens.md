# Miniature camera lens, 5 elements, 5.372 mm, f/2.8

- lens: USRE45941E/embodiment-2
- source: USRE45941E
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.372
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 10 aspheric surfaces. The focal length is 5.372 mm at
f/2.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.035 | 0.605 | 1.497 / 81.6 | element 1, stop, asphere |
| 2 | -19.788 | 0.233 | air | asphere |
| 3 | -4.221 | 0.295 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 13.376 | 0.341 | air | asphere |
| 5 | 3.098 | 0.486 | 1.5247 / 56.26 | element 3, asphere |
| 6 | 4.14 | 0.731 | air | asphere |
| 7 | -2.446 | 0.818 | 1.5247 / 56.26 | element 4, asphere |
| 8 | -1.493 | 0.239 | air | asphere |
| 9 | 3.31 | 0.855 | 1.5247 / 56.26 | element 5, asphere |
| 10 | 1.488 | 0.849 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.803 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.145 | -7.452E-03 | -1.617E-04 | -1.335E-02 | 4.383E-03 | -9.221E-03 | 4.483E-03 | -3.834E-03 |
| 2 | 0 | 1.998E-02 | -2.24E-02 | -1.467E-02 | -1.152E-02 | 3.209E-03 | 0 | 0 |
| 3 | -1.602 | 1.47E-01 | -1.118E-01 | 5.112E-02 | -1.648E-02 | -1.373E-02 | 1.325E-02 | 0 |
| 4 | 0 | 9.526E-02 | -4.06E-02 | 1.128E-02 | 1.414E-02 | -1.462E-02 | 5.794E-03 | 0 |
| 5 | -11.308 | -4.356E-02 | -4.909E-03 | -2.662E-03 | 2.513E-03 | 0 | 0 | 0 |
| 6 | 0.271 | -4.106E-02 | -3.596E-03 | 3.64E-07 | 6.811E-04 | 0 | 0 | 0 |
| 7 | -0.334 | 5.62E-02 | -4.763E-02 | 2.579E-02 | -7.309E-03 | 9.426E-04 | 0 | 0 |
| 8 | -0.653 | 3.109E-02 | -6.202E-03 | -9.889E-04 | 1.388E-03 | -1.345E-04 | 0 | 0 |
| 9 | -12.446 | -7.078E-02 | 1.54E-02 | -1.993E-03 | 4.351E-05 | 2.09E-05 | 1.538E-06 | -1.03E-08 |
| 10 | -4.788 | -4.561E-02 | 1.071E-02 | -2.036E-03 | 2.488E-04 | -1.998E-05 | 9.963E-07 | -2.502E-08 |
| 12 | 0.003209 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.372 | mm | 0.0215 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.747 | mm | 0.03 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.638 | mm | 0.0451 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
