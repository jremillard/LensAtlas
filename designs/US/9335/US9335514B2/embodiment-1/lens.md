# Miniature camera lens, 5 elements, 1.29 mm, f/1.85

- lens: US9335514B2/embodiment-1
- source: US9335514B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 1.85
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.29 mm at f/1.85, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.543 | 0.456 | 1.65 / 21.5 | element 1, asphere |
| 2 | 64.803 | 0.284 | air | asphere |
| 3 | infinity | 0.023 | air | stop |
| 4 | -49.467 | 0.422 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.26 | 0.03 | air | asphere |
| 6 | -3.462 | 0.23 | 1.65 / 21.5 | element 3, asphere |
| 7 | 3.823 | 0.046 | air | asphere |
| 8 | -2.781 | 0.558 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.436 | 0.03 | air | asphere |
| 10 | 0.847 | 0.28 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.355 | 0.375 | air | asphere |
| 12 | infinity | 0.24 | 1.517 / 64.2 |  |
| 13 | infinity | 0.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -58.653 | 2.8101E-01 | -8.0525E-02 | -1.185E-01 | 6.2503E-01 | -7.5196E-01 | 3.7407E-01 | -1.518E-02 |
| 2 | -85 | 5.5982E-01 | 2.0965E+00 | -3.1239E+01 | 1.9255E+02 | -6.1294E+02 | 1.0001E+03 | -6.6089E+02 |
| 4 | 7.7712 | -2.4187E-01 | 6.8993E+00 | -3.3457E+01 | -3.577E+03 | 7.0894E+04 | -5.1847E+05 | 1.3086E+06 |
| 5 | -0.37856 | -3.1985E+00 | 1.2334E+01 | -6.501E+01 | 7.2133E+02 | -6.8E+03 | 2.8677E+04 | -4.4482E+04 |
| 6 | 45.014 | -4.2265E+00 | 1.183E+01 | -3.2274E+01 | 2.1256E+02 | -2.3111E+03 | 1.1089E+04 | -1.6148E+04 |
| 7 | -90 | -4.475E-01 | -2.9275E+00 | 5.5575E+00 | -1.1157E+00 | 9.8157E-02 | 8.7363E-02 | -2.0845E+00 |
| 8 | 12.713 | 1.6254E+00 | -8.1112E+00 | 1.0036E+01 | 5.0063E+01 | -1.8604E+02 | 2.4814E+02 | -1.2798E+02 |
| 9 | -4.0772 | -2.3487E+00 | 1.1681E+01 | -4.2536E+01 | 9.509E+01 | -9.813E+01 | 3.5965E+01 | -1.1102E+00 |
| 10 | -8.1252 | -5.6578E-01 | 7.0502E-01 | -2.3178E+00 | 6.311E+00 | -9.0817E+00 | 6.7125E+00 | -1.9986E+00 |
| 11 | -3.6318 | -6.2529E-01 | 1.1961E+00 | -2.3185E+00 | 3.29E+00 | -2.8967E+00 | 1.3805E+00 | -2.7084E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.08 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.88 | mm | 0.00704 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
