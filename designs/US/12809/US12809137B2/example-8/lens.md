# Zoom lens, 9 elements, 11.73 to 26.97 mm, f/5.11 to 7.43

- lens: US12809137B2/example-8
- source: US12809137B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.73 to 26.97
- f_number: 5.11 to 7.43
- half_field_deg: 55 to 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 11.73 to 26.97 mm
at f/5.11 to 7.43, with a half field of 55 to 25.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 11.73 | 5.11 | 55 | 20.84 | 12.49 | 1.49 |
| 2 | 16.58 | 5.85 | 40.5 | 10.93 | 12.43 | 7.15 |
| 3 | 26.97 | 7.43 | 25.1 | 1.65 | 9.86 | 19.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0502 | 2.9855 | 1.48749 / 70.24 | element 1 |
| 2 | 122.3975 | 0.05 | air |  |
| 3 | 54.6086 | 1 | 1.755 / 52.32 | element 2 |
| 4 | 11.4381 | 8.3925 | air |  |
| 5 | -77.3072 | 1.1512 | 1.54436 / 56.03 | element 3, asphere |
| 6 | 28.2014 | 0.5001 | air | asphere |
| 7 | 25.6954 | 1.9524 | 1.95906 / 17.47 | element 4 |
| 8 | 42.0031 | d8 | air |  |
| 9 | 9.8684 | 1.771 | 1.66121 / 20.35 | element 5, asphere |
| 10 | 13.7826 | 0.3581 | air | asphere |
| 11 | 30.5666 | 2.0501 | 2.00272 / 19.32 | element 6 |
| 12 | 11.7395 | 0.1585 | air |  |
| 13 | 14.7771 | 1.8124 | 1.72916 / 54.68 | element 7 |
| 14 | -30.4967 | 2.279 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 41.0204 | 2.5005 | 1.43875 / 94.66 | element 8 |
| 17 | -28.8036 | d17 | air |  |
| 18 | -15.8489 | 3 | 1.54436 / 56.03 | element 9, asphere |
| 19 | -19.9697 | 16.73 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.8964777E-05 | 9.9230973E-08 | 1.0287633E-10 | 1.0082632E-11 | -8.5746587E-14 |
| 6 | 0 | -6.1246923E-05 | 2.5957763E-08 | 6.1825164E-10 | 1.0949247E-11 | -1.4831158E-13 |
| 9 | 0 | 2.8895245E-06 | 6.96587E-07 | 7.0862634E-08 | -2.2426313E-09 | 0 |
| 10 | 0 | 7.3488641E-05 | 1.6492673E-06 | 4.9045973E-08 | -1.5099422E-09 | 0 |
| 18 | 0 | 3.2980077E-04 | 6.78042E-07 | -4.0067226E-08 | 4.7546341E-10 | -2.1384872E-12 |
| 19 | 0 | 3.4349034E-04 | 7.7831456E-07 | -1.5671603E-08 | 9.3739793E-11 | -1.2606162E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.73 | mm | 0.0469 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.73 | mm | 0.0669 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 16.58 | mm | 0.0663 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.73 | mm | 0.0669 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 26.97 | mm | 0.108 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.73 | mm | 0.0669 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
