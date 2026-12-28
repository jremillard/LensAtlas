# Miniature camera lens, 6 elements, 5.41 mm, f/2.3

- lens: US10209489B2/example-6
- source: US10209489B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 2.3
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.41 mm at f/2.3, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.805 | 0.79 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -39.739 | 0.06 | air | asphere |
| 3 | -35.053 | 0.21 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 4.349 | 0.299 | air | asphere |
| 5 | 465.673 | 0.638 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -4.236 | 0.255 | air | asphere |
| 7 | -2.015 | 0.26 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -2.276 | 0.759 | air | asphere |
| 9 | -13.366 | 0.632 | 1.6142 / 25.6 | element 5, asphere |
| 10 | -17.747 | 0.358 | air | asphere |
| 11 | -2.625 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -54.051 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.466E-04 | 8.169E-03 | -6.569E-03 | 4.473E-03 | -2.516E-03 | 1.39E-03 | -3.046E-04 |
| 2 | 0 | -6.706E-02 | 2.156E-01 | -3.636E-01 | 3.914E-01 | -2.637E-01 | 1.075E-01 | -2.135E-02 |
| 3 | 0 | -1.424E-01 | 3.341E-01 | -4.461E-01 | 3.716E-01 | -1.621E-01 | 2.896E-02 | -1.791E-03 |
| 4 | 0 | -9.278E-02 | 1.477E-01 | -1.089E-01 | 2.061E-02 | 6.522E-02 | -5.023E-02 | 1.185E-02 |
| 5 | 0 | -6.342E-02 | -8.307E-03 | -2.529E-02 | 5.36E-02 | -4.185E-02 | 2.471E-02 | -8.001E-03 |
| 6 | 0 | -7.894E-02 | 8.528E-03 | -4.625E-02 | -3.034E-03 | 6.538E-02 | -4.591E-02 | 7.971E-03 |
| 7 | 0 | -4.189E-02 | 1.152E-01 | -1.653E-01 | 1.238E-01 | -3.416E-02 | -1.86E-03 | -1.049E-03 |
| 8 | 0 | 9.893E-03 | 8.493E-02 | -4.248E-02 | 1.462E-02 | -4.625E-03 | 8.413E-04 | 9.65E-06 |
| 9 | 0 | -1.242E-01 | 1.031E-01 | -5.508E-02 | 1.186E-02 | 4.091E-04 | -9.043E-04 | 1.649E-04 |
| 10 | 0 | -1.332E-01 | 8.567E-02 | -2.656E-02 | 2.677E-03 | 4.068E-04 | -1.203E-04 | 8.3E-06 |
| 11 | 0 | -6.851E-02 | 3.892E-02 | -7.508E-03 | 7.403E-04 | -1.111E-05 | -6.429E-06 | 6.158E-07 |
| 12 | 0 | -4.158E-03 | -4.916E-03 | 8.538E-04 | -3.029E-05 | -3.623E-06 | 2.829E-07 | -9.74E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0216 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.249 | mm | 0.026 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.012 | mm | 0.0481 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.854 | mm | 0.0628 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -50.324 | mm | 0.403 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -93.286 | mm | 0.746 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.179 | mm | 0.0414 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
