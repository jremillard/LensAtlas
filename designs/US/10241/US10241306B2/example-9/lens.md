# Telephoto lens, 18 elements, 460.561 mm, f/3.81

- lens: US10241306B2/example-9
- source: US10241306B2
- example: Example 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 460.561
- f_number: 3.81
- half_field_deg: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements and one aspheric surface. The focal length is 460.561 mm at
f/3.81, with a half field of 1.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.585 | 13 | 1.48749 / 70.23 | element 1 |
| 2 | 1550.011 | 47 | air |  |
| 3 | 83.672 | 19.7 | 1.43875 / 94.66 | element 2 |
| 4 | 561.585 | 24.34 | air |  |
| 5 | 215.802 | 3.588 | 1.6968 / 55.53 | element 3 |
| 6 | 52.249 | 17 | 1.43875 / 94.66 | element 4 |
| 7 | 1149.881 | 1.116 | air |  |
| 8 | 83.478 | 14.5 | 1.43875 / 94.66 | element 5 |
| 9 | -135.67 | 2.8 | 1.7725 / 49.6 | element 6 |
| 10 | 108.163 | 45.091 | air |  |
| 11 | 201.384 | 7 | 1.71736 / 29.52 | element 7 |
| 12 | -874.411 | 9.753 | air |  |
| 13 | infinity | 19 | air | stop |
| 14 | -230.408 | 1 | 1.634 / 23.1 | element 8, asphere |
| 15 | -68.28 | 0.6 | 1.51742 / 52.43 | element 9 |
| 16 | 30.624 | 28.21 | air |  |
| 17 | 31.232 | 1 | 1.92286 / 20.88 | element 10 |
| 18 | 25.271 | 5 | 1.497 / 81.54 | element 11 |
| 19 | -195.708 | 3.6 | air |  |
| 20 | 86.152 | 3.669 | 1.8081 / 22.76 | element 12 |
| 21 | -43.751 | 0.9 | 1.741 / 52.64 | element 13 |
| 22 | 26.477 | 3.883 | air |  |
| 23 | -50.133 | 0.9 | 1.83481 / 42.73 | element 14 |
| 24 | 60.796 | 3.3 | air |  |
| 25 | 53.028 | 6.7 | 1.68893 / 31.07 | element 15 |
| 26 | -28.074 | 2.5 | 1.92286 / 20.88 | element 16 |
| 27 | -64.741 | 3.486 | air |  |
| 28 | 59.175 | 11 | 1.61293 / 37 | element 17 |
| 29 | -30.502 | 2.5 | 1.92286 / 20.88 | element 18 |
| 30 | -64.979 | 31.265422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 7.515E-07 | -5.116E-10 | -1E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 460.561 | mm | 1.84 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.26 | mm | 0.23 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
