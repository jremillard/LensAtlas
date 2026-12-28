# Camera lens, 13 elements, 25.77 mm, f/1.28

- lens: US10663705B2/example-9
- source: US10663705B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.77
- f_number: 1.28
- half_field_deg: 23.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 25.77 mm
at f/1.28, with a half field of 23.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2001.088 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 22.789 | 8.41 | air | asphere |
| 3 | 35.991 | 4.83 | 1.95375 / 32.32 | element 2 |
| 4 | 1807.6 | 0.4 | air |  |
| 5 | 50.246 | 3.14 | 2.00069 / 25.46 | element 3 |
| 6 | 234.306 | 1.5 | 1.51742 / 52.43 | element 4 |
| 7 | 17.304 | 9.97 | air |  |
| 8 | -27.245 | 3 | 1.48749 / 70.23 | element 5 |
| 9 | -50.147 | 1.5 | 1.85478 / 24.8 | element 6 |
| 10 | 27.655 | 7.47 | 1.788 / 47.37 | element 7 |
| 11 | -52.785 | 0.2 | air |  |
| 12 | 52.554 | 4.4 | 1.72916 / 54.68 | element 8 |
| 13 | -88.981 | 0.2 | air |  |
| 14 | 29.031 | 5.3 | 1.72916 / 54.68 | element 9 |
| 15 | -494.693 | 0.6 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 141.241 | 1.2 | 1.7847 / 26.29 | element 10 |
| 18 | 17.29 | 6.71 | air |  |
| 19 | 26.523 | 3.64 | 2.001 / 29.13 | element 11 |
| 20 | 164.404 | 2.1 | air |  |
| 21 | 130.893 | 1.93 | 1.68893 / 31.07 | element 12 |
| 22 | 19.289 | 8.61 | air |  |
| 23 | 36.901 | 4.45 | 1.88202 / 37.22 | element 13, asphere |
| 24 | -69.881 | 10.79 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.427 | 3.69032E-06 | -1.58361E-09 |
| 23 | 0 | -2.78737E-06 | -3.91587E-08 |
| 24 | 0 | -4.39512E-07 | -4.96676E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.77 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
