# Camera lens, 9 elements, 31.55 mm, f/3.52

- lens: US12078781B2/example-9
- source: US12078781B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.55
- f_number: 3.52
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 31.55 mm at f/3.52, with a half field of 23.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.5824 | 2.05 | 1.88202 / 37.22 | element 1, asphere |
| 2 | 15.0471 | 2.86 | air | asphere |
| 3 | 19.0059 | 3.28 | 1.76182 / 26.52 | element 2 |
| 4 | -27.8262 | 4.05 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.4817 | 1.59 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -15.9723 | 0.5 | air | asphere |
| 8 | -36.5253 | 1 | 1.92286 / 20.88 | element 4 |
| 9 | 29.4758 | 6.5 | 1.43875 / 94.66 | element 5 |
| 10 | -11.8166 | 0.22 | air |  |
| 11 | 3545.4494 | 4.57 | 1.72916 / 54.68 | element 6 |
| 12 | -15.0394 | 1.5 | air |  |
| 13 | 40.7393 | 2.9 | 1.98613 / 16.48 | element 7 |
| 14 | -184.1466 | 0.71 | 1.95375 / 32.32 | element 8 |
| 15 | 15.0001 | 13.35 | air |  |
| 16 | 35.741 | 1.2 | 1.48749 / 70.24 | element 9 |
| 17 | 27.3588 | 21.67 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.033638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.9790571E-04 | -1.0171476E-05 | 1.8028661E-07 | -1.4067896E-09 | -2.281488E-11 | 6.1433666E-13 | -3.866235E-15 |
| 2 | 0 | 4.1841533E-04 | -9.0162694E-06 | 5.21778E-08 | 3.1301232E-09 | -7.3651672E-11 | -4.5160923E-13 | 1.9511796E-14 |
| 6 | 0 | 2.9642567E-04 | -5.638206E-07 | -1.0919051E-08 | -1.8507702E-09 | 1.0563231E-11 | 2.8766649E-13 | -1.3720703E-15 |
| 7 | 0 | 4.2978301E-04 | 8.792835E-07 | -2.8637486E-09 | -1.389986E-09 | 6.0352072E-12 | 2.046527E-13 | -3.0795803E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.55 | mm | 0.126 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
