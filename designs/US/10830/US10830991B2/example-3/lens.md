# Wide-angle lens, 14 elements, 12 mm, f/1.43

- lens: US10830991B2/example-3
- source: US10830991B2
- example: Example 3, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.43
- half_field_deg: 45.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 14 elements and 4 aspheric surfaces. The focal length is 12 mm at
f/1.43, with a half field of 45.17 degrees.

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
- Half field: 45.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.532 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 16.489 | 4 | air |  |
| 3 | 31.116 | 2 | 1.497 / 81.61 | element 2, asphere |
| 4 | 9.958 | 12.94 | air | asphere |
| 5 | -17.003 | 1.5 | 1.497 / 81.61 | element 3 |
| 6 | -76.992 | 4.38 | 1.84666 / 23.78 | element 4 |
| 7 | -39.331 | 3.17 | air |  |
| 8 | 46.215 | 6.2 | 1.72916 / 54.68 | element 5 |
| 9 | -21.146 | 1.5 | 1.69895 / 30.13 | element 6 |
| 10 | 31.663 | 3.46 | 1.43875 / 94.93 | element 7 |
| 11 | 1873.641 | 0.4 | air |  |
| 12 | 30.282 | 5.04 | 1.80518 / 25.42 | element 8 |
| 13 | -190.27 | 1.2 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 40.175 | 4.44 | 1.43875 / 94.93 | element 9 |
| 16 | -51.308 | 0.4 | air |  |
| 17 | 543.044 | 4.77 | 1.43875 / 94.93 | element 10 |
| 18 | -18.15 | 1.5 | 1.64769 / 33.79 | element 11 |
| 19 | 72.975 | 5.02 | air |  |
| 20 | -576.372 | 2 | 1.88202 / 37.22 | element 12, asphere |
| 21 | 208.102 | 0.4 | air | asphere |
| 22 | 33.612 | 7.78 | 1.43875 / 94.93 | element 13 |
| 23 | -15.137 | 2.1 | air |  |
| 24 | -21.002 | 2 | 2.00069 / 25.46 | element 14 |
| 25 | -24.744 | 10.73 | air |  |
| 26 | infinity | 4 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.33231E-05 | -1.04214E-07 | 6.27652E-10 | 0 |
| 4 | -0.241 | 6.68858E-06 | -2.99234E-07 | 3.41965E-10 | 0 |
| 20 | 0 | -5.87962E-05 | -3.15433E-07 | 5.54064E-10 | 0 |
| 21 | 0 | 4.8127E-06 | -1.79503E-07 | 1.84575E-09 | -1.22394E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.175 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
