# Camera lens, 12 elements, 23.84 mm, f/1.45

- lens: US9329362B2/example-5
- source: US9329362B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.84
- f_number: 1.45
- half_field_deg: 30.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 23.84 mm at f/1.45, with a half field of
30.75 degrees.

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
- Half field: 30.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.654 | 1.5 | 1.5168 / 64.2 | element 1 |
| 2 | 21.837 | 6.91 | air |  |
| 3 | -113.605 | 1.5 | 1.5168 / 64.2 | element 2 |
| 4 | 41.239 | 5.34 | air |  |
| 5 | 38.235 | 3.71 | 1.883 / 40.8 | element 3 |
| 6 | -250.212 | 0.3 | air |  |
| 7 | 65.386 | 2 | 1.62041 / 60.3 | element 4 |
| 8 | -1417.002 | 0.2 | air |  |
| 9 | 27.118 | 6.98 | 1.883 / 40.8 | element 5 |
| 10 | -82.926 | 3.51 | 1.8081 / 22.8 | element 6 |
| 11 | 24.188 | 3.55 | air |  |
| 12 | infinity | 7.44 | air | stop |
| 13 | -10.921 | 1.3 | 1.8061 / 40.7 | element 7, asphere |
| 14 | -15.47 | 0.15 | air | asphere |
| 15 | 162.144 | 5.12 | 1.883 / 40.8 | element 8 |
| 16 | -14.134 | 1.22 | 1.75211 / 25.1 | element 9 |
| 17 | -124.649 | 4.14 | 1.883 / 40.8 | element 10 |
| 18 | -20.466 | 1 | air |  |
| 19 | -55.253 | 3.31 | 1.497 / 81.6 | element 11 |
| 20 | -21.859 | 1.21 | 1.51742 / 52.4 | element 12 |
| 21 | 800.978 | 10 | air |  |
| 22 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.878365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -0.8988232 | 1.8947884E-04 | -1.4957505E-04 | 4.096606E-04 | -1.8494412E-04 | 2.3926597E-05 | 8.9679619E-06 | -2.719697E-06 |
| 14 | -0.9062178 | -7.2691235E-05 | 7.4831621E-04 | -6.4099271E-04 | 4.7240349E-04 | -1.8581759E-04 | 3.0411433E-05 | 3.9651513E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | -2.5227426E-07 | 1.5258946E-07 | -9.2045049E-10 | -4.8858898E-09 | 3.3574702E-10 | 7.3872241E-11 | -8.4047068E-12 |
| 14 | -2.5927741E-06 | 3.3213767E-07 | 3.1183329E-08 | -1.2441849E-08 | 7.7954554E-10 | 1.1603892E-10 | -1.9345948E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | -3.9515642E-13 | 7.1326566E-14 | -1.0318035E-16 | -1.562644E-16 |
| 14 | 4.6243693E-13 | 9.2310024E-14 | -7.7291813E-15 | 1.8590567E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.84 | mm | 0.0954 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.72 | mm | 0.0549 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
