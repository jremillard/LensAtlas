# Projection lens, 11 elements, 49.94 mm, f/2.8

- lens: US5099361A/embodiment-4
- source: US5099361A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.94
- f_number: 2.8
- half_field_deg: 34.1
- magnification: -0.0553
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 11 elements and 5 aspheric surfaces. The focal
length is 49.94 mm at f/2.8, with a half field of 34.1 degrees. It is used at a magnification of
-0.0553.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 849.977 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.163 | 8.4 | 1.51825 / 63.8 | element 1, asphere |
| 2 | infinity | 5.18 | air |  |
| 3 | 49.67 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 29.101 | 9.39 | air | asphere |
| 5 | 937.536 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 28.141 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -49.674 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 303.305 | 6.11 | air | asphere |
| 18 | -310.381 | 10.7 | 1.68083 / 55.1 | element 10, asphere |
| 19 | -54.486 | 0.25 | air |  |
| 20 | 275.356 | 11.05 | 1.77622 / 49.4 | element 11, asphere |
| 21 | -108.456 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 |  |
| 23 | infinity | 0.09536787 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0230105 | 2.511178E-08 | -1.943356E-11 | -3.619595E-15 | 8.095271E-19 |
| 4 | 0.03295092 | -4.594244E-08 | 7.461787E-11 | 4.135199E-13 | -3.071122E-16 |
| 17 | 25.04243 | 1.782731E-07 | -1.529465E-12 | 2.164382E-14 | -7.725707E-18 |
| 18 | 10.32711 | -2.772488E-07 | 1.544648E-10 | 2.193979E-14 | -1.042978E-17 |
| 20 | -5.525461 | -1.231838E-07 | 8.516421E-11 | 1.510178E-14 | 1.229936E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.94 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the projection magnification 18.09 and counts from the screen. Here it is
  1/-18.09. The object distance and the last thickness are calculated from it.
