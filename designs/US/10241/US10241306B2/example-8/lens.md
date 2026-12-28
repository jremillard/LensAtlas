# Telephoto lens, 18 elements, 489.99 mm, f/4.08

- lens: US10241306B2/example-8
- source: US10241306B2
- example: Example 8, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.99
- f_number: 4.08
- half_field_deg: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements and one aspheric surface. The focal length is 489.99 mm at
f/4.08, with a half field of 1.25 degrees.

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
- Half field: 1.25 degrees.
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
| 7 | 1149.881 | 1.115 | air |  |
| 8 | 83.478 | 14.5 | 1.43875 / 94.66 | element 5 |
| 9 | -135.67 | 2.8 | 1.7725 / 49.6 | element 6 |
| 10 | 108.163 | 45.091 | air |  |
| 11 | 201.384 | 7 | 1.71736 / 29.52 | element 7 |
| 12 | -874.411 | 9.753 | air |  |
| 13 | infinity | 19 | air | stop |
| 14 | -230.408 | 2.2 | 1.63493 / 23.9 | element 8 |
| 15 | -73.008 | 0.349 | air |  |
| 16 | -68.28 | 1 | 1.53071 / 55.69 | element 9 |
| 17 | 30.624 | 28.21 | air | asphere |
| 18 | 31.232 | 1 | 1.92286 / 20.88 | element 10 |
| 19 | 25.271 | 5 | 1.48749 / 70.23 | element 11 |
| 20 | -195.708 | 3.6 | air |  |
| 21 | 86.152 | 3.669 | 1.8081 / 22.76 | element 12 |
| 22 | -43.751 | 0.9 | 1.741 / 52.64 | element 13 |
| 23 | 26.477 | 3.883 | air |  |
| 24 | -50.133 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 60.796 | 3.3 | air |  |
| 26 | 53.028 | 6.7 | 1.68893 / 31.07 | element 15 |
| 27 | -28.074 | 2.5 | 1.92286 / 20.88 | element 16 |
| 28 | -64.741 | 3.486 | air |  |
| 29 | 61.094 | 11 | 1.62004 / 36.26 | element 17 |
| 30 | -30.502 | 2.5 | 1.92286 / 20.88 | element 18 |
| 31 | -64.979 | 34.595784 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -1.9239E-06 | -2.5932E-09 | 1.278E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.99 | mm | 1.96 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.582 | mm | 0.245 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
