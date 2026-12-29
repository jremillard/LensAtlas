# Zoom lens, 9 elements, 3.4 to 31.9 mm, f/3.14 to 6.67

- lens: US9519125B2/embodiment-4
- source: US9519125B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 31.9
- f_number: 3.14 to 6.67
- half_field_deg: 42.09 to 5.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 3.4 to 31.9 mm at
f/3.14 to 6.67, with a half field of 42.09 to 5.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 3.14 | 42.09 | 0.61 | 9.82 | 1.96 | 2.53 |
| 2 | 10.48 | 4.93 | 16.35 | 5.75 | 3.75 | 6.88 | 2.47 |
| 3 | 31.9 | 6.67 | 5.51 | 12.57 | 0.5 | 11.59 | 2.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.739 | 0.55 | 2.001 / 29.13 | element 1 |
| 2 | 9.132 | 3.03 | 1.6968 / 55.46 | element 2 |
| 3 | 181.391 | d3 | air |  |
| 4 | -54.344 | 0.42 | 1.8061 / 40.73 | element 3 |
| 5 | 3.97 | 1.45 | air |  |
| 6 | 8.457 | 0.55 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 4.87 | 0.22 | air | asphere |
| 8 | 5.773 | 1.03 | 2.1021 / 16.77 | element 5 |
| 9 | 8.325 | d9 | air |  |
| 10 | 3.793 | 1.7 | 1.5891 / 61.25 | element 6, asphere |
| 11 | -13.034 | 0.31 | air | asphere |
| 12 | 5.414 | 1 | 1.8061 / 33.27 | element 7 |
| 13 | -6.551 | 0.35 | 1.8052 / 25.46 | element 8 |
| 14 | 2.91 | d14 | air |  |
| 15 | -40.632 | 1.78 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -5.998 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 4.21652 | -6.46395E-03 | 3.38221E-04 | -7.00717E-06 | 4.60746E-08 |
| 7 | -2.31069 | -4.79531E-03 | 4.27816E-04 | -1.10635E-05 | 1.8835E-07 |
| 10 | -0.53401 | 1.07771E-03 | 2.42696E-04 | 7.04463E-05 | 0 |
| 11 | -25.17855 | 2.69722E-03 | 6.16071E-04 | 4.17768E-05 | 8.30321E-06 |
| 15 | 38.74433 | 1.32269E-03 | -3.3187E-04 | 2.69343E-05 | -1.6519E-06 |
| 16 | -0.10019 | 2.70694E-03 | -3.55227E-04 | 2.10731E-05 | -9.66365E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10.48 | mm | 0.0419 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
