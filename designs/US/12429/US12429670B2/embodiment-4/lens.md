# Infrared lens, 5 elements, 0.85 mm, f/1.38

- lens: US12429670B2/embodiment-4
- source: US12429670B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.85
- f_number: 1.38
- half_field_deg: 68.4
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.85 mm
at f/1.38, with a half field of 68.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.873 | 0.671 | 1.625 / 21.8 | element 1, asphere |
| 2 | 1.5408 | 0.604 | air | asphere |
| 3 | 3.512 | 0.576 | 1.616 / 23.5 | element 2, asphere |
| 4 | 2.3242 | 0.717 | air | asphere |
| 5 | infinity | -0.005 | air | stop |
| 6 | 5.6408 | 0.812 | 1.778 / 25.5 | element 3, asphere |
| 7 | -1.5138 | 0.108 | air | asphere |
| 8 | 4.0549 | 0.547 | 1.535 / 56 | element 4, asphere |
| 9 | 25.2033 | 0.152 | air | asphere |
| 10 | infinity | 0.433 | air |  |
| 11 | 3.85 | 0.474 | 1.634 / 20.4 | element 5, asphere |
| 12 | -17.0827 | 0.407 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.701258 | 8.0462198E-02 | -3.4981748E-02 | 1.1240813E-02 | -2.4728849E-03 | 3.6618114E-04 | -3.4483973E-05 | 1.8515861E-06 |
| 2 | -0.587271 | -9.0895569E-02 | 1.5641152E-01 | -3.3329938E-01 | 3.3636873E-01 | -1.8463639E-01 | 5.611943E-02 | -8.1917525E-03 |
| 3 | -5.31504 | -1.2506982E-01 | 1.5396995E-01 | -1.3168908E-01 | 1.2650537E-01 | -8.4624845E-02 | 3.1855943E-02 | -6.2115352E-03 |
| 4 | 5.01288 | 9.8943344E-02 | 1.24287E+00 | -8.597368E+00 | 5.1134175E+01 | -1.7505022E+02 | 3.4796953E+02 | -3.585484E+02 |
| 6 | 15.2485 | -1.477721E-02 | 5.7288379E-02 | -1.2513447E-01 | 5.3630128E-01 | -9.351196E-01 | 9.3795395E-01 | -3.6175782E-01 |
| 7 | 0.732335 | 1.0849443E-01 | -1.2040176E-01 | 5.2767597E-01 | -1.3444916E+00 | 2.3532243E+00 | -2.1942397E+00 | 9.1616101E-01 |
| 8 | -0.946968 | 7.3648029E-02 | -1.1901167E-01 | 5.474054E-01 | -1.6167451E+00 | 3.0785272E+00 | -3.5062451E+00 | 2.2087415E+00 |
| 9 | -99 | -1.5300565E-01 | 3.2514727E-02 | 1.2305127E+00 | -7.4922365E+00 | 2.4928993E+01 | -4.9891599E+01 | 5.9611797E+01 |
| 11 | -7.15132 | -3.7684473E-01 | 2.9205745E-01 | -3.3030592E+00 | 1.415922E+01 | -3.8046529E+01 | 6.3015073E+01 | -6.1972794E+01 |
| 12 | -64.497 | -6.4858351E-02 | -3.3002353E-01 | 9.7679986E-01 | -2.14632E+00 | 3.192998E+00 | -3.0139552E+00 | 1.7667599E+00 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.2897225E-08 | 0 |
| 2 | 3.4888064E-04 | 0 |
| 3 | 0 | 0 |
| 4 | 1.4515084E+02 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -5.6687536E-01 | 0 |
| 9 | -3.9190036E+01 | 1.0969169E+01 |
| 11 | 3.3373374E+01 | -7.5543905E+00 |
| 12 | -5.9127411E-01 | 8.6781854E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.85 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.68 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.95 | mm | 0.0716 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
