# Telephoto lens, 4 elements, 15.8 mm, f/2.8

- lens: US12436364B2/embodiment-4
- source: US12436364B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.8
- f_number: 2.8
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 15.8 mm at f/2.8, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.425 | air | stop |
| 2 | 9.2911 | 1.036 | 1.589 / 61.3 | element 1 |
| 3 | -185.3292 | 0.065 | air |  |
| 4 | 3.8039 | 0.905 | 1.545 / 56.1 | element 2, asphere |
| 5 | 6.3689 | 0.04 | air | asphere |
| 6 | 4.6557 | 0.681 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.4677 | 0.713 | air | asphere |
| 8 | 21.9355 | 0.44 | 1.669 / 19.5 | element 4, asphere |
| 9 | 25.2474 | 0.59 | air | asphere |
| 10 | infinity | 0.353 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.45398 | 1.810644E-03 | 1.212651E-03 | -4.601436E-04 | 1.63494E-04 | -3.459215E-05 | 3.844347E-06 | -1.90739E-07 |
| 5 | -9.02712 | -1.075145E-02 | 2.242584E-02 | -2.440501E-02 | 1.773889E-02 | -8.230337E-03 | 2.451625E-03 | -4.665397E-04 |
| 6 | -1.58505 | -6.949752E-03 | 1.296376E-02 | -2.061643E-02 | 1.717249E-02 | -8.572655E-03 | 2.702224E-03 | -5.405294E-04 |
| 7 | 0 | 1.526405E-02 | -1.562696E-02 | 2.55594E-03 | 3.130491E-03 | -3.374747E-03 | 1.597692E-03 | -4.04192E-04 |
| 8 | 0 | 3.345912E-02 | -1.760081E-02 | 9.144587E-03 | -3.314768E-03 | 5.418522E-06 | 5.373366E-04 | -2.116074E-04 |
| 9 | 0 | 2.384946E-02 | -1.43453E-02 | 1.042624E-02 | -6.452479E-03 | 2.56559E-03 | -5.848502E-04 | 6.377914E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 4 | 0 | 0 | 0 |
| 5 | 5.469417E-05 | -3.593288E-06 | 1.011619E-07 |
| 6 | 6.643711E-05 | -4.575011E-06 | 1.352198E-07 |
| 7 | 5.276894E-05 | -2.793654E-06 | 0 |
| 8 | 3.489355E-05 | -2.213646E-06 | 0 |
| 9 | -9.635419E-07 | -2.734476E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.8 | mm | 0.0632 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.05 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.41 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.7 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 237.3 | mm | 1.9 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
