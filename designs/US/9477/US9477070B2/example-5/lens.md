# Camera lens, 15 elements, 18.6 mm, f/3.62

- lens: US9477070B2/example-5
- source: US9477070B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.6
- f_number: 3.62
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 7 aspheric surfaces. The focal length is 18.6 mm at f/3.62, with a half field of 41.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.72339 | 1.61 | 1.92286 / 18.9 | element 1 |
| 2 | 53.51146 | 5.618 | 1.59282 / 68.63 | element 2 |
| 3 | 313.61063 | 0.1 | air |  |
| 4 | 49.31365 | 3.916 | 1.7725 / 49.6 | element 3 |
| 5 | 148.63382 | 0.803 | air |  |
| 6 | 165.03262 | 1.55 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.08802 | 6.179 | air |  |
| 8 | -58.41497 | 0.85 | 1.83481 / 42.73 | element 5 |
| 9 | 41.01028 | 0.1 | air |  |
| 10 | 26.47227 | 4.9 | 1.92286 / 20.88 | element 6 |
| 11 | -43.97987 | 2.293 | air |  |
| 12 | -24.56194 | 1 | 1.8208 / 42.71 | element 7, asphere |
| 13 | 2065.44103 | 20.778 | air | asphere |
| 14 | infinity | 1.5 | air | stop |
| 15 | 23.59887 | 3.013 | 1.5176 / 63.5 | element 8, asphere |
| 16 | -79.28234 | 1.945 | air | asphere |
| 17 | 34.02971 | 6.245 | 1.497 / 81.54 | element 9 |
| 18 | -15.55765 | 0.7 | 1.92119 / 23.96 | element 10 |
| 19 | -37.11178 | 1.533 | air |  |
| 20 | -47.09441 | 2.71 | 1.91082 / 35.25 | element 11 |
| 21 | -15.22428 | 0.8 | 1.755 / 52.32 | element 12 |
| 22 | 60.44638 | 5.956 | air |  |
| 23 | 27.09447 | 4 | 1.6935 / 53.2 | element 13, asphere |
| 24 | -23.20068 | 4 | air | asphere |
| 25 | -28.84118 | 0.81 | 1.83481 / 42.73 | element 14 |
| 26 | 20 | 3.062 | 1.51742 / 52.43 | element 15 |
| 27 | -133.78822 | 10.18 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 14.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.1385673E-05 | 1.1324415E-06 | 6.1840057E-07 | -4.557471E-08 | 1.2538773E-10 | 5.2137037E-11 | 2.8677689E-12 |
| 12 | 0 | -5.2163858E-05 | -1.7086452E-05 | -9.3966775E-07 | 3.494967E-07 | 1.1105935E-08 | -1.7641515E-09 | -1.7773251E-10 |
| 13 | 0 | -7.4424939E-05 | -6.8987344E-06 | -2.552879E-06 | 1.7034394E-07 | 6.5173513E-08 | 4.4797421E-10 | -8.0358868E-10 |
| 15 | 0 | -5.0223685E-06 | -7.0174214E-06 | 9.6418958E-07 | 1.8350273E-08 | -2.2739081E-08 | 2.847345E-11 | 4.1758486E-10 |
| 16 | 0 | 1.081127E-05 | -9.3611116E-06 | 2.3546382E-06 | -1.0020231E-07 | -1.9471198E-08 | 1.2250662E-09 | 8.6116305E-11 |
| 23 | 0 | -1.1616063E-06 | -1.7297596E-05 | -7.7252873E-07 | 1.553438E-07 | 1.2980565E-08 | -2.0516125E-09 | -2.1073452E-10 |
| 24 | 0 | 1.8619109E-05 | 1.5270991E-05 | 1.0518202E-06 | 2.8927266E-08 | 7.553219E-10 | -9.4989857E-10 | -4.6357926E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.7608831E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | -2.8926118E-12 | 4.8867784E-13 | 1.4491338E-13 | 8.9668702E-15 | -1.6729028E-15 | 1.038064E-16 | -8.0456611E-18 |
| 13 | -5.3436213E-11 | -5.5531369E-13 | 1.040779E-12 | 1.2684742E-13 | -1.5318882E-14 | -2.362906E-16 | 2.5060741E-17 |
| 15 | -1.7907428E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 3.5752192E-12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 2.3710746E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 8.7467998E-12 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.6 | mm | 0.0744 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
