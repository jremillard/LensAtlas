# Camera lens, 11 elements, 56.98 mm, f/1.25

- lens: US9531942B2/example-3
- source: US9531942B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.98
- f_number: 1.25
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 56.98 mm at f/1.25, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.41 | 2.59 | 1.48749 / 70.2 | element 1 |
| 2 | 1252.6 | 0.15 | air |  |
| 3 | 32.582 | 9.16 | 1.497 / 81.6 | element 2 |
| 4 | 177.38 | 0.15 | air |  |
| 5 | 31.661 | 4.54 | 1.497 / 81.6 | element 3 |
| 6 | 55.403 | 0.4 | air |  |
| 7 | 28.432 | 3.99 | 1.883 / 40.8 | element 4 |
| 8 | 51.536 | 1.3 | 1.75211 / 25.1 | element 5 |
| 9 | 28.992 | 2.96 | air |  |
| 10 | 89.503 | 1.21 | 1.673 / 38.2 | element 6 |
| 11 | 15.974 | 6.22 | air |  |
| 12 | infinity | 11.59 | air | stop |
| 13 | -187.802 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 74.266 | 0.39 | air | asphere |
| 15 | -193.91 | 6.96 | 1.883 / 40.8 | element 8 |
| 16 | -13.865 | 1.21 | 1.6668 / 33 | element 9 |
| 17 | 29.688 | 6.63 | 1.883 / 40.8 | element 10 |
| 18 | -55.427 | 0.9 | air |  |
| 19 | 289.87 | 1.81 | 1.48749 / 70.2 | element 11 |
| 20 | -289.87 | 10 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 4.685894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1 | 3.8393566E-04 | -6.2592552E-04 | 1.477835E-04 | -1.4352983E-05 | -4.3588543E-06 | 1.1550101E-06 | -8.1701706E-09 |
| 14 | -1 | 3.2574414E-04 | -5.1485989E-04 | 1.1258987E-04 | -1.045219E-05 | -3.6580954E-06 | 1.2413561E-06 | -8.9862297E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | -2.0799721E-08 | 1.8896154E-09 | -7.7228059E-11 | -3.5277023E-12 | 5.6690635E-12 | -7.1519452E-13 | -3.4765348E-14 |
| 14 | -1.9808269E-08 | 4.6427534E-09 | -2.0450812E-10 | -4.804073E-11 | 6.9487622E-12 | -5.5600157E-14 | -5.2312313E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | 9.49641E-15 | -1.8369342E-16 | -3.5656606E-17 | 1.5813241E-18 |
| 14 | 3.3641818E-15 | 6.5265695E-17 | -1.2833819E-17 | 3.4385862E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.98 | mm | 0.228 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.53 | mm | 0.0661 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
