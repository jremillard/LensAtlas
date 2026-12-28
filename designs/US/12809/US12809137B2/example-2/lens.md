# Zoom lens, 9 elements, 14.15 to 25.47 mm, f/5.16 to 6.73

- lens: US12809137B2/example-2
- source: US12809137B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.15 to 25.47
- f_number: 5.16 to 6.73
- half_field_deg: 50.3 to 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 5 aspheric surfaces. The focal length is 14.15 to 25.47 mm
at f/5.16 to 6.73, with a half field of 50.3 to 29.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.15 | 5.16 | 50.3 | 20.11 | 7.51 | 18.97 |
| 2 | 20.01 | 5.91 | 36.8 | 7.25 | 7.64 | 24.67 |
| 3 | 25.47 | 6.73 | 29.3 | 1.5 | 11.34 | 27.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.5646 | 0.9998 | 1.755 / 52.32 | element 1 |
| 2 | 13.6046 | 0.1 | 1.51876 / 54.04 | element 2 |
| 3 | 12.8339 | 8.0407 | air | asphere |
| 4 | -57.4271 | 0.6134 | 1.53409 / 55.87 | element 3, asphere |
| 5 | 86.1806 | 2.1969 | air | asphere |
| 6 | 29.0825 | 2.453 | 1.80518 / 25.42 | element 4 |
| 7 | 81.6358 | d7 | air |  |
| 8 | 21.3209 | 2.5002 | 1.64 / 60.08 | element 5 |
| 9 | -307.5563 | 4.9665 | air |  |
| 10 | infinity | 2.2159 | air | stop |
| 11 | 23.5669 | 2.1243 | 1.43875 / 94.66 | element 6 |
| 12 | -42.1695 | 0.0501 | air |  |
| 13 | 22.2438 | 1.5035 | 2.0033 / 28.27 | element 7 |
| 14 | -54.731 | 0.1552 | air |  |
| 15 | -26.3701 | 0.4989 | 1.84666 / 23.78 | element 8 |
| 16 | 13.7741 | d16 | air |  |
| 17 | -13.6908 | 3.0447 | 1.53409 / 55.87 | element 9, asphere |
| 18 | -10.0899 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.4144228E-06 | -4.0237638E-07 | -1.4771692E-09 | 2.4999494E-11 |
| 4 | 0 | -7.160889E-05 | 3.1754587E-06 | -2.0972651E-08 | 6.3029066E-11 |
| 5 | 0 | -8.4320691E-05 | 3.9763276E-06 | -2.7712795E-08 | 6.9669402E-11 |
| 17 | 0 | -3.0312463E-04 | -3.6724154E-07 | 1.1031744E-08 | -1.0668581E-09 |
| 18 | 0 | -1.1704879E-04 | -1.3119162E-06 | 3.9493446E-08 | -6.9261491E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.15 | mm | 0.0566 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.97 | mm | 0.0759 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.01 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.67 | mm | 0.0987 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 25.47 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.98 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
