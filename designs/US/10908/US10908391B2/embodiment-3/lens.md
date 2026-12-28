# Infrared lens, 4 elements, 1.82 mm, f/1.13

- lens: US10908391B2/embodiment-3
- source: US10908391B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.82
- f_number: 1.13
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.82 mm at f/1.13, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.128 | air | stop |
| 2 | 1.616 | 0.483 | 1.617 / 23.5 | element 1, asphere |
| 3 | 4.279 | 0.213 | air | asphere |
| 4 | 6.859 | 0.412 | 1.617 / 23.5 | element 2, asphere |
| 5 | -2.981 | -0.203 | air | asphere |
| 6 | infinity | 0.379 | air |  |
| 7 | -0.549 | 0.259 | 1.617 / 23.5 | element 3, asphere |
| 8 | -0.697 | 0.03 | air | asphere |
| 9 | 0.755 | 0.329 | 1.617 / 23.5 | element 4, asphere |
| 10 | 0.816 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.508 / 64.2 |  |
| 12 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.538 | 3.4465E-02 | -1.0327E-01 | -2.3089E-01 | 5.119E-01 | -6.3797E-01 | 9.6238E-02 | 0 |
| 3 | -0.32727 | -1.9986E-01 | -1.2856E-01 | -6.9671E-01 | 1.8689E+00 | -1.7639E+00 | 5.2487E-01 | 0 |
| 4 | 5.2683 | -3.5267E-01 | 7.1607E-02 | -2.1467E+00 | 6.3377E+00 | -8.427E+00 | 3.6892E+00 | 0 |
| 5 | -2.3254 | -1.7158E-01 | -8.8779E-01 | 5.1286E-01 | 3.4558E+00 | -5.5776E+00 | 2.3144E+00 | 0 |
| 7 | -1.1743 | 1.8183E+00 | -1.1593E+01 | 4.401E+01 | -9.7015E+01 | 1.2881E+02 | -9.3644E+01 | 2.8316E+01 |
| 8 | -0.59418 | 5.2592E-01 | -1.1826E+00 | 2.4903E+00 | 5.0417E+00 | -2.2058E+01 | 2.6602E+01 | -1.0507E+01 |
| 9 | -7.3567 | 3.9642E-01 | -2.2432E+00 | 5.5166E+00 | -8.6605E+00 | 8.0194E+00 | -4.0114E+00 | 8.4088E-01 |
| 10 | -1 | -7.5371E-01 | 1.0268E+00 | -1.3955E+00 | 1.2296E+00 | -6.4955E-01 | 1.8367E-01 | -2.1355E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.64 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
