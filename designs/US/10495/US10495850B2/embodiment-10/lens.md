# Miniature camera lens, 6 elements, 5.74 mm, f/2.77

- lens: US10495850B2/embodiment-10
- source: US10495850B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 2.77
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.74 mm at f/2.77, with a half field of 34.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.61 | 0.777 | 1.614 / 26 | element 1, asphere |
| 2 | 6.979 | 1.521 | air | asphere |
| 3 | 4.656 | 2.187 | 1.544 / 56 | element 2, asphere |
| 4 | -7.62 | 0.024 | air | asphere |
| 5 | infinity | 0.258 | air | stop |
| 6 | -192.308 | 0.4 | 1.582 / 30.2 | element 3, asphere |
| 7 | 2.804 | 0.124 | air | asphere |
| 8 | 4.202 | 1.646 | 1.511 / 56.8 | element 4, asphere |
| 9 | -2.593 | 0.04 | air | asphere |
| 10 | 2.632 | 0.533 | 1.544 / 56 | element 5, asphere |
| 11 | 1.96 | 1.662 | air | asphere |
| 12 | -18.658 | 0.46 | 1.566 / 37.4 | element 6, asphere |
| 13 | 3.534 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.093411 | -1.5273E-06 | 1.9824E-07 | -4.2149E-09 | 0 | 0 | 0 | 0 |
| 2 | -0.1642 | -2.6211E-04 | 7.332E-05 | -2.6669E-06 | 0 | 0 | 0 | 0 |
| 3 | -1.7433 | -2.5909E-03 | -2.6932E-05 | -1.1039E-04 | 0 | 0 | 0 | 0 |
| 4 | -0.38758 | -1.6091E-03 | -1.7343E-03 | 4.0396E-05 | 0 | 0 | 0 | 0 |
| 6 | -90 | -4.8624E-02 | 2.0811E-02 | -8.1665E-03 | 0 | 0 | 0 | 0 |
| 7 | -0.78183 | -5.8457E-02 | 2.1525E-02 | -6.573E-03 | 2.4525E-03 | -6.6203E-04 | 0 | 0 |
| 8 | -30.144 | 3.9153E-02 | -3.6405E-02 | 1.8418E-02 | -3.719E-03 | 2.474E-04 | 0 | 0 |
| 9 | -0.5708 | -9.8638E-03 | 6.7003E-03 | -7.2299E-03 | 3.4427E-03 | -9.0581E-04 | 1.27E-04 | 0 |
| 10 | -10.678 | 2.903E-02 | -2.8647E-02 | 1.0336E-02 | -3.2575E-03 | 6.5945E-04 | -5.7596E-05 | 0 |
| 11 | -1.7569 | -1.4411E-02 | 2.1283E-03 | -2.935E-03 | 1.3096E-03 | -2.6628E-04 | 2.6787E-05 | -1.1142E-06 |
| 12 | -90 | -9.2242E-02 | 3.3809E-02 | -1.1191E-02 | 3.0421E-03 | -5.2691E-04 | 5.1948E-05 | -2.2452E-06 |
| 13 | -21.34 | -3.9403E-02 | 1.1227E-02 | -2.6511E-03 | 4.3839E-04 | -4.6164E-05 | 2.7548E-06 | -6.9818E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.16 | mm | 0.289 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.67 | mm | 0.0454 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.55 | mm | 0.156 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
