# Wide-angle lens, 5 elements, 1.699 mm, f/2.22

- lens: US12032138B2/embodiment-5
- source: US12032138B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.699
- f_number: 2.22
- half_field_deg: 50.02
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.699 mm at
f/2.22, with a half field of 50.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0244 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.846040416 | 0.273 | 1.671 / 19.23 | element 1, asphere |
| 2 | -2.235234539 | 0.475 | air | asphere |
| 3 | infinity | 0.051 | air | stop |
| 4 | 29.44206849 | 0.442 | 1.535 / 55.69 | element 2, asphere |
| 5 | -1.308272358 | 0.108 | air | asphere |
| 6 | -1.607600287 | 0.23 | 1.671 / 19.23 | element 3, asphere |
| 7 | -3.55529651 | 0.13 | air | asphere |
| 8 | -1.387577381 | 0.761 | 1.535 / 55.69 | element 4, asphere |
| 9 | -0.520817908 | 0.025 | air | asphere |
| 10 | 0.75493318 | 0.25 | 1.635 / 23.96 | element 5, asphere |
| 11 | 0.395849238 | 0.435 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.00997 | 1.564708E-01 | -2.242805E-01 | 2.512697E-01 | -1.880483E-01 | 9.285718E-02 | -3.170524E-02 | 8.542867E-03 |
| 2 | -14.71919 | 1.90483E-01 | -3.853429E-01 | 5.696561E-01 | -5.341804E-01 | 3.000943E-01 | -9.091671E-02 | 1.138134E-02 |
| 4 | -1033.305 | 2.011675E-01 | -1.564352E+01 | 3.933286E+02 | -6.958934E+03 | 8.354465E+04 | -6.651612E+05 | 3.321211E+06 |
| 5 | -7.041563 | -8.957128E-01 | -2.509766E-01 | -1.824161E+01 | 2.514395E+02 | -1.481814E+03 | 4.067976E+03 | -4.478825E+03 |
| 6 | -3.64522 | -8.538494E-01 | 6.688766E-01 | -2.628997E+01 | 2.475229E+02 | -1.127629E+03 | 2.377048E+03 | -2.445233E+02 |
| 7 | 11.78327 | -1.487063E-01 | -7.896078E-02 | -1.04742E-01 | 5.002483E-02 | 1.780568E-01 | 7.58008E-01 | 0 |
| 8 | -2.864965 | 3.960476E-02 | -2.055525E-01 | -1.194354E-01 | 4.417411E-02 | 1.931254E-01 | 3.170186E-01 | 0 |
| 9 | -2.822566 | -3.578945E-01 | -6.238399E-01 | 3.579659E+00 | -8.221721E+00 | 1.008352E+01 | -6.000051E+00 | 1.363291E+00 |
| 10 | -4.294774 | -2.267097E-01 | 1.392747E-01 | -1.549157E-01 | 1.614623E-01 | -9.58677E-02 | 2.805413E-02 | -3.149669E-03 |
| 11 | -3.223963 | -2.017088E-01 | 1.018774E-01 | -3.822215E-02 | 9.396409E-03 | -1.472675E-03 | 8.290946E-06 | 2.621846E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.806959E-03 | 1.979542E-04 |
| 2 | 0 | 0 |
| 4 | -9.362658E+06 | 1.129261E+07 |
| 5 | 0 | 0 |
| 6 | -7.360057E+03 | 8.585436E+03 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6991 | mm | 0.0068 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.243 | mm | 0.106 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.358 | mm | 0.0189 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.616 | mm | 0.0369 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.196 | mm | 0.00957 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.803 | mm | 0.0144 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
