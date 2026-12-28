# Wide-angle lens, 11 elements, 12.36 mm, f/4.1

- lens: US9341825B2/example-1
- source: US9341825B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.36
- f_number: 4.1
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing
apparatus including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 12.36
mm at f/4.1, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.48 | 3.5 | 1.7725 / 49.6 | element 1 |
| 2 | 13.585 | 8.031 | air |  |
| 3 | 363.241 | 3 | 1.7725 / 49.6 | element 2 |
| 4 | 14.785 | 6.14 | air | asphere |
| 5 | 41.413 | 3 | 1.84666 / 23.8 | element 3 |
| 6 | 252.681 | 18.246 | air |  |
| 7 | 32.111 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 21.588 | 3 | 1.54814 / 45.8 | element 5 |
| 9 | -69.778 | 8.857 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 12.571 | 2 | 1.48749 / 70.4 | element 6 |
| 12 | -20.081 | 1 | 1.7725 / 49.6 | element 7 |
| 13 | -40.683 | 4.652 | air |  |
| 14 | -21.445 | 2.4 | 1.48749 / 70.2 | element 8, asphere |
| 15 | -10.823 | 0.8 | air |  |
| 16 | -18.759 | 1.697 | 1.79952 / 42.2 | element 9 |
| 17 | 10.613 | 6.5 | 1.48749 / 70.4 | element 10 |
| 18 | -11.579 | 1 | air |  |
| 19 | -10.012 | 1.5 | 1.7725 / 49.6 | element 11 |
| 20 | -13.233 | 20.512266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.57723E-05 | -1.16818E-07 | -2.55655E-10 | -2.78214E-12 |
| 14 | 0 | -2.11457E-04 | -3.16202E-07 | -7.37882E-08 | 2.63416E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.36 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
