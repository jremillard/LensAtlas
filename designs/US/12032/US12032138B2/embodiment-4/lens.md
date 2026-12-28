# Wide-angle lens, 5 elements, 1.664 mm, f/2.22

- lens: US12032138B2/embodiment-4
- source: US12032138B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.664
- f_number: 2.22
- half_field_deg: 50.32
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.664 mm at
f/2.22, with a half field of 50.32 degrees.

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
- Half field: 50.3235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.212692544 | 0.295 | 1.671 / 19.23 | element 1, asphere |
| 2 | -2.353218186 | 0.407 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 150 | 0.404 | 1.535 / 55.69 | element 2, asphere |
| 5 | -1.624568567 | 0.086 | air | asphere |
| 6 | -2.259492398 | 0.23 | 1.671 / 19.23 | element 3, asphere |
| 7 | -5.911900359 | 0.092 | air | asphere |
| 8 | -1.292681798 | 0.742 | 1.535 / 55.69 | element 4, asphere |
| 9 | -0.518274011 | 0.025 | air | asphere |
| 10 | 0.762733139 | 0.251 | 1.635 / 23.96 | element 5, asphere |
| 11 | 0.419817663 | 0.475 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99.04746 | 9.31932E-02 | 9.407081E-02 | -6.119221E-01 | 1.313805E+00 | -1.585812E+00 | 1.159302E+00 | -5.02559E-01 |
| 2 | -38.22945 | 2.682417E-01 | -8.230468E-01 | 1.822652E+00 | -2.527034E+00 | 2.11444E+00 | -9.604714E-01 | 1.807222E-01 |
| 4 | 1366.238 | -5.444894E-02 | 1.435463E+01 | -9.75089E+02 | 2.799283E+04 | -4.475629E+05 | 4.235984E+06 | -2.357026E+07 |
| 5 | -5.206487 | -8.857149E-01 | -8.639828E+00 | 1.604646E+02 | -1.454415E+03 | 7.035148E+03 | -1.735077E+04 | 1.665416E+04 |
| 6 | 7.068748 | -1.560177E+00 | 5.772382E+00 | -1.554759E+02 | 2.379977E+03 | -2.046906E+04 | 1.045674E+05 | -3.116139E+05 |
| 7 | 49.24171 | -2.435795E-01 | -6.064707E-01 | 3.85807E-01 | 9.017278E+00 | -4.456068E+01 | 9.104281E+01 | -6.290348E+01 |
| 8 | -16.86189 | 1.778832E-01 | -3.515511E-01 | 1.583195E-01 | -1.992396E+00 | 4.616882E+00 | -3.893792E+00 | 1.482932E+00 |
| 9 | -3.276269 | -5.88574E-01 | 1.023994E+00 | -2.053317E+00 | 4.15374E+00 | -4.13055E+00 | 1.579145E+00 | -9.584068E-02 |
| 10 | -4.186216 | -1.356016E-01 | -1.830063E-01 | 5.416513E-01 | -7.14484E-01 | 5.570054E-01 | -2.691661E-01 | 7.922823E-02 |
| 11 | -3.608826 | -1.693301E-01 | 4.099324E-02 | 7.749907E-02 | -1.297364E-01 | 9.431543E-02 | -3.971671E-02 | 1.003563E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.176021E-01 | -1.12923E-02 |
| 2 | 0 | 0 |
| 4 | 7.113321E+07 | -8.974005E+07 |
| 5 | 0 | 0 |
| 6 | 4.982839E+05 | -3.29823E+05 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.294565E-02 | 8.945482E-04 |
| 11 | -1.426665E-03 | 8.896422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6642 | mm | 0.00666 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.592 | mm | 0.0927 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.013 | mm | 0.0241 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.623 | mm | 0.045 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.215 | mm | 0.00972 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.063 | mm | 0.0165 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
