# Wide-angle lens, 5 elements, 1.684 mm, f/2.22

- lens: US12032138B2/embodiment-3
- source: US12032138B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.684
- f_number: 2.22
- half_field_deg: 50.02
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.684 mm at
f/2.22, with a half field of 50.02 degrees.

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
- Half field: 50.0169 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.064082872 | 0.286 | 1.671 / 19.23 | element 1, asphere |
| 2 | -2.753149855 | 0.393 | air | asphere |
| 3 | infinity | 0.041 | air | stop |
| 4 | 150 | 0.473 | 1.535 / 55.69 | element 2, asphere |
| 5 | -1.386827981 | 0.106 | air | asphere |
| 6 | -1.83050415 | 0.23 | 1.671 / 19.23 | element 3, asphere |
| 7 | -4.700797107 | 0.166 | air | asphere |
| 8 | -1.090933961 | 0.632 | 1.535 / 55.69 | element 4, asphere |
| 9 | -0.412195389 | 0.025 | air | asphere |
| 10 | 1.336497305 | 0.296 | 1.635 / 23.96 | element 5, asphere |
| 11 | 0.464817917 | 0.401 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -142.6271 | 2.525482E-02 | 2.230567E-01 | -7.531966E-01 | 1.511822E+00 | -1.979705E+00 | 1.682815E+00 | -8.809405E-01 |
| 2 | -36.55427 | 1.867594E-01 | -5.506207E-01 | 1.558697E+00 | -2.988408E+00 | 3.605559E+00 | -2.509457E+00 | 8.526472E-01 |
| 4 | -1500 | -5.597762E-01 | 9.857601E+00 | 2.529464E+01 | -6.285743E+03 | 1.364299E+05 | -1.453366E+06 | 8.545599E+06 |
| 5 | -10.23944 | -2.469643E+00 | 2.534838E+01 | -3.287408E+02 | 2.445355E+03 | -1.051996E+04 | 2.545814E+04 | -3.15848E+04 |
| 6 | 6.240956 | -1.961292E+00 | -3.26015E+00 | 2.71735E+02 | -4.404751E+03 | 3.45012E+04 | -1.504785E+05 | 3.747634E+05 |
| 7 | -67.79407 | -1.73091E+00 | 1.355883E+01 | -5.426903E+01 | -4.041995E+00 | 7.037535E+02 | -2.443155E+03 | 3.963962E+03 |
| 8 | -7.703244 | -1.445576E+00 | 1.188288E+01 | -1.959826E+01 | -1.05508E+02 | 5.574518E+02 | -1.150325E+03 | 1.259343E+03 |
| 9 | -3.998071 | -2.044199E+00 | 1.180432E+01 | -5.422858E+01 | 1.832942E+02 | -4.071941E+02 | 5.649029E+02 | -4.677351E+02 |
| 10 | -2.839178 | -6.067516E-03 | -1.077204E-01 | -6.157438E-02 | 1.425055E-01 | -1.011132E-01 | 5.107061E-02 | -1.984562E-02 |
| 11 | -5.300994 | 5.390889E-02 | -1.787022E-01 | 9.983482E-02 | -8.136932E-03 | -1.762096E-02 | 9.231451E-03 | -1.845429E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.555679E-01 | -3.126661E-02 |
| 2 | -5.905563E-02 | -2.396073E-02 |
| 4 | -2.656006E+07 | 3.407416E+07 |
| 5 | 1.464443E+04 | 0 |
| 6 | -4.986627E+05 | 2.753043E+05 |
| 7 | -3.238982E+03 | 1.074991E+03 |
| 8 | -7.265073E+02 | 1.748685E+02 |
| 9 | 2.109765E+02 | -3.987533E+01 |
| 10 | 4.69305E-03 | -4.66077E-04 |
| 11 | 1.006827E-04 | 7.99818E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6836 | mm | 0.00673 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.583 | mm | 0.0927 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.563 | mm | 0.0205 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.575 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.932 | mm | 0.00746 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.284 | mm | 0.0103 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 11.6955): element focal length evidently computed at
  the 555 nm reference wavelength while the index of this high-dispersion lens is the d-line value.
- **Doubtful value** `f_element3` (calculated -4.61634): same, 1.671/19.23 index vs 555 nm focal
  length.
