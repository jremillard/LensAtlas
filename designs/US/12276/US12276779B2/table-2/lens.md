# Wide-angle lens, 8 elements, 2.868 mm, f/2.2

- lens: US12276779B2/table-2
- source: US12276779B2
- example: Table 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.868
- f_number: 2.2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens,
camera module and camera". It has 8 elements and 6 aspheric surfaces. The focal length is 2.868 mm
at f/2.2, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.819722 | 0.602392 | 1.901 / 37.05 | element 1 |
| 2 | 2.854768 | 2.138819 | air |  |
| 3 | -5.726532 | 1.070475 | 1.693 / 53.2 | element 2, asphere |
| 4 | 363.784943 | 1.14669 | air | asphere |
| 5 | -12.38521 | 0.910028 | 2.001 / 25.44 | element 3 |
| 6 | -4.731318 | 0.152955 | air |  |
| 7 | infinity | 0.569157 | air | stop in the patent, stop |
| 8 | -5.067608 | 1.030129 | 1.456 / 90.27 | 7 in the patent, element 4 |
| 9 | -3.008328 | 0.458779 | air | 8 in the patent |
| 10 | 7.910199 | 1.489988 | 1.593 / 68.53 | 9 in the patent, element 5, asphere |
| 11 | -6.313031 | 0.231864 | air | 10 in the patent, asphere |
| 12 | -11.756423 | 0.44996 | 1.762 / 26.61 | 11 in the patent, element 6 |
| 13 | 2.950239 | 1.924232 | 1.593 / 68.53 | 12 in the patent, element 7 |
| 14 | 26.757152 | 0.684653 | air | 13 in the patent |
| 15 | 8.172556 | 1.639889 | 1.497 / 81.52 | 14 in the patent, element 8, asphere |
| 16 | -20 | 0.953293 | air | 15 in the patent, asphere |
| 17 | infinity | 0.5 | 1.517 / 64.21 | 16 in the patent |
| 18 | infinity | 2.046704 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -4.217173 | 1.706092E-02 | -1.780814E-03 | 1.102268E-04 | -3.870196E-06 | 0 |
| 4 | 49.999997 | 2.889048E-02 | 2.977625E-04 | 1.560866E-04 | 3.308395E-05 | 0 |
| 10 | 5.665537 | 6.620032E-05 | 2.293509E-04 | -5.538413E-05 | 9.671675E-06 | -6.115581E-07 |
| 11 | -2.123293 | 1.972482E-03 | 3.127328E-04 | -5.462441E-05 | 1.138465E-05 | -5.986376E-07 |
| 15 | 3.029134 | -7.157074E-04 | 2.398514E-05 | -4.390625E-06 | -5.317827E-07 | 1.658888E-08 |
| 16 | 4.095426 | 7.276872E-04 | 1.101406E-05 | 1.165218E-05 | -1.917691E-06 | 5.258389E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.868 | mm | 0.0115 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
