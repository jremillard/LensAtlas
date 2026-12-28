# Miniature camera lens, 5 elements, 5.92 mm, f/2.45

- lens: US10890738B2/embodiment-7
- source: US10890738B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.92
- f_number: 2.45
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.92 mm at f/2.45, with a half field of 23.7 degrees.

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
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.533 | air | stop |
| 2 | 1.591 | 0.78 | 1.545 / 56.1 | element 1, asphere |
| 3 | 34.833 | 0.264 | air | asphere |
| 4 | 12.166 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 3.232 | 0.277 | air | asphere |
| 6 | infinity | 0.005 | air |  |
| 7 | -6.084 | 0.23 | 1.614 / 26 | element 3, asphere |
| 8 | -22.433 | 1.078 | air | asphere |
| 9 | -9.234 | 0.459 | 1.669 / 19.5 | element 4, asphere |
| 10 | -4.159 | 0.512 | air | asphere |
| 11 | -5.789 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | 7.261 | 0.6 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30048 | 8.6306E-03 | 4.134E-03 | 2.7547E-03 | -4.196E-03 | 2.7108E-03 | 0 | 0 |
| 3 | 71.114 | 3.3371E-02 | -1.3464E-02 | -7.1312E-03 | 1.99E-02 | -8.1604E-03 | 0 | 0 |
| 4 | 89.714 | 3.0759E-02 | 4.5735E-02 | -2.0701E-01 | 4.94E-01 | -4.587E-01 | 1.3702E-01 | 0 |
| 5 | -4.5455 | 2.9596E-02 | 1.5241E-01 | -3.9208E-01 | 1.0703E+00 | -7.1133E-01 | 0 | 0 |
| 7 | -90 | 2.4059E-02 | 3.2985E-01 | -6.6285E-01 | 1.2897E+00 | -1.0963E+00 | 2.962E-01 | 0 |
| 8 | -90 | 1.3357E-01 | 2.2924E-01 | -4.0739E-01 | 5.2608E-01 | -2.7693E-01 | 4.9952E-03 | 0 |
| 9 | 7.9829 | 2.8226E-02 | -2.0474E-02 | 1.6618E-02 | -3.3506E-03 | -2.5451E-03 | 1.358E-03 | -1.8521E-04 |
| 10 | -42.831 | -5.2368E-02 | 2.6367E-02 | -8.2719E-03 | 9.2402E-03 | -5.9646E-03 | 1.6116E-03 | -1.5722E-04 |
| 11 | 0.13136 | -1.914E-01 | 1.788E-02 | 7.0775E-02 | -4.5956E-02 | 1.3383E-02 | -1.9058E-03 | 1.0618E-04 |
| 12 | 1.5912 | -1.9648E-01 | 8.3681E-02 | -1.7915E-02 | 3.4072E-04 | 7.1865E-04 | -1.6858E-04 | 1.4433E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.92 | mm | 0.0237 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.65 | mm | 0.0532 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.68 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.92 | mm | 0.0874 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
