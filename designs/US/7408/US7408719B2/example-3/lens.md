# Telephoto lens, 11 elements, 152 mm, f/2

- lens: US7408719B2/example-3
- source: US7408719B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 152
- f_number: 2
- half_field_deg: 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Telephoto lens, telephoto lens system, and
imaging system incorporating the same". It has 11 elements with spherical surfaces only. The focal
length is 152 mm at f/2, with a half field of 4.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.554 | 9.12 | 1.48749 / 70.23 | element 1 |
| 2 | -672.762 | 0.2 | air |  |
| 3 | 84.508 | 10.53 | 1.497 / 81.54 | element 2 |
| 4 | 367.236 | 3.2 | air |  |
| 5 | -541.763 | 4.46 | 1.7847 / 26.29 | element 3 |
| 6 | 91.865 | 6.62 | air |  |
| 7 | 88.062 | 11.7 | 1.43875 / 94.93 | element 4 |
| 8 | -235.972 | 1.2 | air |  |
| 9 | 71.162 | 12.17 | 1.78472 / 25.68 | element 5 |
| 10 | -189.493 | 3.97 | 1.744 / 44.78 | element 6 |
| 11 | 62.734 | 29.6899 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 35.645 | 8.5 | 1.6228 / 57.05 | element 7 |
| 14 | 664.086 | 5.19 | 1.71736 / 29.52 | element 8 |
| 15 | 29.582 | 3.09 | air |  |
| 16 | 52.802 | 4.18 | 1.80518 / 25.42 | element 9 |
| 17 | 140.386 | 2.68 | air |  |
| 18 | infinity | 2.5 | 1.60342 / 38.03 | element 10 |
| 19 | 37.142 | 10.51 | air |  |
| 20 | 95.572 | 4.2 | 1.788 / 47.37 | element 11 |
| 21 | -653.223 | 37.47 | air |  |
| 22 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 3.25 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.15 | air |  |
| 26 | infinity | 0.76 | 1.5231 / 54.49 |  |
| 27 | infinity | 1.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 152 | mm | 0.608 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
