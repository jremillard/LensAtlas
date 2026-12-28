# Camera lens, 15 elements, 51.53 mm, f/4.12

- lens: US10095009B2/example-5
- source: US10095009B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.53
- f_number: 4.12
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and one aspheric surface. The focal length is 51.53 mm at f/4.12, with a half field of 15.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.5663 | 4.323 | 1.48749 / 70.23 | element 1 |
| 2 | 4455.0323 | 0.1 | air |  |
| 3 | 80.9477 | 1.71 | 1.62004 / 36.26 | element 2 |
| 4 | 36.5894 | 6.226 | 1.48749 / 70.23 | element 3 |
| 5 | 446.771 | 10.613 | air |  |
| 6 | -232.47 | 1.1 | 1.804 / 46.58 | element 4 |
| 7 | 50.8041 | 1.263 | air |  |
| 8 | -55.5719 | 0.85 | 1.83481 / 42.73 | element 5 |
| 9 | 39.0797 | 2.1 | 1.92286 / 18.9 | element 6 |
| 10 | 360.0866 | 17 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 120.8001 | 0.2 | 1.52409 / 53.79 | element 7, asphere |
| 13 | 55.7603 | 3.354 | 1.6727 / 32.1 | element 8 |
| 14 | 242.6444 | 7.5 | air |  |
| 15 | 61.4302 | 4.5 | 1.497 / 81.54 | element 9 |
| 16 | -20.8247 | 0.3 | air |  |
| 17 | 70.5666 | 0.9 | 1.61293 / 37 | element 10 |
| 18 | 19.8124 | 5.99 | air |  |
| 19 | 24.9885 | 4.51 | 1.7432 / 49.34 | element 11 |
| 20 | -25 | 0.85 | 1.8 / 29.84 | element 12 |
| 21 | 506.8185 | 13.933 | air |  |
| 22 | 121.2112 | 2.454 | 1.92286 / 20.88 | element 13 |
| 23 | -39.7245 | 1 | 1.834 / 37.16 | element 14 |
| 24 | 20.4799 | 7.429 | air |  |
| 25 | -120.5002 | 4 | 1.48749 / 70.23 | element 15 |
| 26 | -35.2921 | 21.551 | air |  |
| 27 | infinity | 0.6 | 1.54763 / 54.98 |  |
| 28 | infinity | 0.81 | air |  |
| 29 | infinity | 1.55 | 1.54763 / 54.98 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.5977199E-05 | -2.5758548E-05 | -3.499771E-06 | 4.0656428E-07 | -1.9671467E-08 | -2.1979498E-09 | 2.8442374E-11 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 12 | 5.5932197E-12 | 2.5280785E-12 | -2.4797637E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.53 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
