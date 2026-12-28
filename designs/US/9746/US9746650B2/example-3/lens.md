# Camera lens, 18 elements, 16.55 mm, f/2.88

- lens: US9746650B2/example-3
- source: US9746650B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.55
- f_number: 2.88
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 5 aspheric surfaces. The focal length is 16.55 mm at f/2.88, with a half field of 44.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.99678 | 1.79 | 1.92286 / 18.9 | element 1 |
| 2 | 63.9373 | 5.522 | 1.755 / 52.32 | element 2 |
| 3 | 195.05992 | 0.1 | air |  |
| 4 | 59.0786 | 5.463 | 1.883 / 40.76 | element 3 |
| 5 | 192.79122 | 0.725 | air |  |
| 6 | 627.02735 | 2 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.59519 | 8.676 | air | asphere |
| 8 | -34.35895 | 1.01 | 1.83481 / 42.72 | element 5 |
| 9 | 34.35895 | 3 | 2.00069 / 25.46 | element 6 |
| 10 | 125.80011 | 0.1 | air |  |
| 11 | 49.82939 | 5.309 | 1.8 / 29.84 | element 7 |
| 12 | -31.71549 | 0.74 | air |  |
| 13 | -23.97541 | 1 | 1.72916 / 54.68 | element 8 |
| 14 | -55.46402 | 24.065 | air |  |
| 15 | 31.23616 | 3.86 | 1.68893 / 31.16 | element 9, asphere |
| 16 | -86.11797 | 3.019 | air |  |
| 17 | infinity | 3.35 | air | stop |
| 18 | 70.00056 | 0.85 | 1.92286 / 18.9 | element 10 |
| 19 | 21.26715 | 5.639 | 1.497 / 81.54 | element 11 |
| 20 | -31.67454 | 1.5 | air |  |
| 21 | -36.77591 | 3.587 | 1.801 / 34.97 | element 12 |
| 22 | -16.15989 | 0.8 | 1.6134 / 44.27 | element 13 |
| 23 | 36.11698 | 5.478 | air |  |
| 24 | 22.66252 | 5.181 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -31.77612 | 2 | air | asphere |
| 26 | -838.3217 | 2.459 | 1.5168 / 64.2 | element 15 |
| 27 | -39.01268 | 1.267 | air |  |
| 28 | -39.83267 | 0.82 | 1.8061 / 40.93 | element 16 |
| 29 | 18.51849 | 3.597 | 1.48749 / 70.24 | element 17 |
| 30 | 59.99935 | 2.922 | air |  |
| 31 | 180.44878 | 3 | 1.92286 / 18.9 | element 18 |
| 32 | -180.44878 | 14.264 | air |  |
| 33 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 5.677951E-05 | -9.9107714E-06 | 6.3151724E-07 | -1.4471388E-09 | -8.7684282E-10 | -2.7965362E-11 | 8.3874377E-13 |
| 7 | 0 | -2.5443972E-05 | 2.7910134E-05 | -7.2391669E-06 | 6.120601E-07 | 6.459279E-09 | -2.421179E-09 | -8.1351334E-11 |
| 15 | 0 | -1.6505926E-05 | 7.1247472E-07 | 4.0120941E-08 | -3.324134E-08 | 2.2077363E-09 | 1.8842384E-10 | -1.4744024E-11 |
| 24 | 0 | -2.8019103E-05 | 4.9221596E-06 | -5.6627353E-07 | -1.5893688E-08 | 3.1562998E-09 | 3.8501889E-10 | 1.1014506E-11 |
| 25 | 0 | 1.3320477E-05 | 1.762666E-06 | -2.1724548E-07 | -1.2582268E-08 | 1.5072585E-09 | 2.4146909E-10 | 2.7296944E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | 1.0734344E-13 | 3.5568984E-15 | -8.0078506E-17 | -1.438303E-17 | -5.1422247E-19 | 3.6116557E-20 |
| 7 | 5.9294218E-12 | 9.1792699E-13 | -1.2832639E-14 | -4.0610296E-15 | 3.8790012E-17 | 5.4875418E-18 |
| 15 | -1.0398613E-12 | 7.5863243E-14 | 0 | 0 | 0 | 0 |
| 24 | -2.5862728E-12 | -4.1562149E-13 | -3.1260025E-14 | 2.3816854E-15 | 8.0657653E-16 | -4.6505118E-17 |
| 25 | -1.2224101E-12 | -1.650622E-13 | -4.4411006E-15 | 9.6920388E-16 | -3.4090174E-17 | 9.7373429E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.55 | mm | 0.0662 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
