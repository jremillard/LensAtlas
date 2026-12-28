# Camera lens, 14 elements, 34.3 mm, f/1.48

- lens: US10254509B2/example-4
- source: US10254509B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.48
- half_field_deg: 31.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 14 elements and 7
aspheric surfaces. The focal length is 34.3 mm at f/1.48, with a half field of 31.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.842 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 23.123 | 9.89 | air |  |
| 3 | 275.962 | 2 | 1.437 / 95.1 | element 2 |
| 4 | 31.624 | 3.86 | air | asphere |
| 5 | 155.242 | 4.1 | 1.92119 / 23.96 | element 3 |
| 6 | -82.944 | 1.5 | 1.59282 / 68.63 | element 4 |
| 7 | -148.594 | 9.53 | air |  |
| 8 | -34.032 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 145.734 | 0.2 | air |  |
| 10 | 46.271 | 10.2 | 1.864 / 40.58 | element 6, asphere |
| 11 | -38.11 | 11.03 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 194.162 | 8.83 | 1.497 / 81.61 | element 7 |
| 14 | -23.318 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | 101.786 | 4.15 | air |  |
| 16 | -58.386 | 5.87 | 1.94595 / 17.98 | element 9 |
| 17 | -31.925 | 4.19 | air |  |
| 18 | 32.251 | 11.75 | 1.53071 / 55.69 | element 10, asphere |
| 19 | -61.461 | 2 | air | asphere |
| 20 | -104.744 | 3.05 | 1.437 / 95.1 | element 11, asphere |
| 21 | -44.736 | 0.2 | air | asphere |
| 22 | 30.278 | 1.5 | 1.85478 / 24.8 | element 12 |
| 23 | 20.46 | 12.25 | air |  |
| 24 | -27.451 | 1.5 | 1.63493 / 23.9 | element 13, asphere |
| 25 | -192.861 | 0.2 | air |  |
| 26 | 61.971 | 4.23 | 1.92119 / 23.96 | element 14 |
| 27 | 928.539 | 12.96 | air |  |
| 28 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.11571E-05 | -2.2833E-09 | -4.32715E-12 |
| 10 | 0 | -9.41858E-06 | 4.81133E-09 | -1.51374E-12 |
| 18 | 0 | -6.37201E-06 | -4.40592E-09 | -4.25233E-13 |
| 19 | 0 | -1.14309E-06 | -5.21476E-09 | 4.47848E-12 |
| 20 | 0 | 7.40261E-07 | -5.59363E-09 | -4.63037E-12 |
| 21 | 0 | 6.57957E-07 | 6.67078E-09 | -1.25454E-11 |
| 24 | 0 | -8.37421E-06 | 8.40465E-09 | -2.85295E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.3 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.235 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
