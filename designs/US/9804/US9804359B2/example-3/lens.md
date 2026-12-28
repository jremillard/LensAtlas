# Miniature camera lens, 6 elements, 5.25 mm, f/2.4

- lens: US9804359B2/example-3
- source: US9804359B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.25
- f_number: 2.4
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.25 mm at f/2.4, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.727 | 0.617 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 32.201 | 0.032 | air | asphere |
| 3 | 9.306 | 0.253 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 2.701 | 0.313 | air | asphere |
| 5 | 2.737 | 0.25 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 2.432 | 0.154 | air | asphere |
| 7 | 10.599 | 0.963 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -16.293 | 0.483 | air | asphere |
| 9 | 28.554 | 1.019 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -104.758 | 0.074 | air | asphere |
| 11 | 509.641 | 0.617 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.782 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.275E-03 | 1.506E-02 | -2.502E-02 | 1.022E-02 | 7.481E-03 | -5.453E-03 | -8.124E-04 |
| 2 | 0 | 1.959E-01 | -4.86E-01 | 5.801E-01 | -3.682E-01 | 1.007E-01 | 2.512E-03 | -6.153E-03 |
| 3 | 0 | 2.046E-01 | -5.048E-01 | 6.007E-01 | -3.345E-01 | 4.385E-02 | 3.063E-02 | -8.429E-03 |
| 4 | 0 | 5.203E-02 | -1.042E-01 | 1.51E-01 | -6.225E-02 | -5.391E-03 | 4.785E-03 | 5.905E-03 |
| 5 | 0 | -1.06E-01 | -4.784E-02 | 6.187E-02 | -5.829E-02 | 5.494E-02 | -3.991E-02 | 1.413E-02 |
| 6 | 0 | -9.13E-02 | -1.97E-02 | -7.342E-05 | 1.771E-02 | -1.223E-02 | 2.304E-03 | 1.605E-03 |
| 7 | 0 | 5.377E-04 | 2.258E-02 | -2.567E-02 | 9.879E-03 | -2.336E-04 | 3.34E-04 | -2.582E-04 |
| 8 | 0 | -4.852E-02 | 3.138E-02 | -1.518E-02 | 6.993E-03 | -4.409E-04 | -6.411E-04 | 1.341E-04 |
| 9 | 0 | -8.287E-02 | 4.796E-03 | -9.858E-03 | 7.177E-04 | 1.049E-03 | -4.345E-04 | 7.745E-05 |
| 10 | 0 | -4.018E-03 | -1.192E-02 | 1.593E-03 | 2.292E-05 | 5.31E-07 | -6.085E-09 | -1.503E-07 |
| 11 | 0 | -2.087E-02 | 1.821E-03 | 5.452E-05 | 6.776E-06 | -3.291E-06 | 1.679E-07 | 1.106E-09 |
| 12 | 0 | -5.508E-02 | 1.107E-02 | -1.315E-03 | 6.066E-05 | -2.695E-07 | 2.391E-08 | -6.295E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.25 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.389 | mm | 0.0271 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.078 | mm | 0.0486 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.265 | mm | 0.458 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.164 | mm | 0.0973 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 35.413 | mm | 0.283 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.131 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
