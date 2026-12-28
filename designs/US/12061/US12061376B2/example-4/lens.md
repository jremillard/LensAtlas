# Camera lens, 12 elements, 51 mm, f/1.47

- lens: US12061376B2/example-4
- source: US12061376B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51
- f_number: 1.47
- half_field_deg: 24.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, and image capture device and camera system using the imaging optical system". It has
12 elements and 6 aspheric surfaces. The focal length is 51 mm at f/1.47, with a half field of 24.07
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0651 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.4737 | 8.4631 | 1.94595 / 18 | element 1 |
| 2 | 358.7117 | 0.2 | air |  |
| 3 | 197.7756 | 1.5 | 1.48749 / 70.4 | element 2 |
| 4 | 26.3321 | 25.4184 | air |  |
| 5 | -27.8556 | 3.9866 | 1.80998 / 40.9 | element 3, asphere |
| 6 | -45.2786 | 0.2 | air | asphere |
| 7 | 142.5003 | 1.5 | 1.8061 / 33.3 | element 4 |
| 8 | 46.1149 | 13.897 | 1.497 / 81.6 | element 5 |
| 9 | -51.1811 | 0.2 | air |  |
| 10 | 106.3792 | 11.6861 | 1.8042 / 46.5 | element 6 |
| 11 | -61.1209 | 0.2 | air |  |
| 12 | 459.0307 | 8.0301 | 1.8042 / 46.5 | element 7 |
| 13 | -58.377 | 1 | 1.72825 / 28.3 | element 8 |
| 14 | 35.7948 | 1.4413 | air |  |
| 15 | 44.5054 | 9.606 | 1.72916 / 54.7 | element 9 |
| 16 | -95.3391 | 1 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 59.4343 | 2.0771 | 1.68948 / 31 | element 10, asphere |
| 19 | 22.2511 | 18.9488 | air | asphere |
| 20 | 1728.2052 | 5.1523 | 1.94595 / 18 | element 11 |
| 21 | -47.9003 | 9.3432 | air |  |
| 22 | -33.7163 | 2 | 1.80998 / 40.9 | element 12, asphere |
| 23 | -81.7996 | 15.24 | air | asphere |
| 24 | infinity | 1.41 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.998296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.11365E-05 | -1.07669E-08 | -1.28093E-11 | 2.06627E-14 |
| 6 | 0 | 2.14007E-05 | -8.32835E-09 | -1.37409E-11 | 1.42535E-14 |
| 18 | 0 | -6.10967E-06 | 1.04431E-08 | -2.68757E-11 | 2.51332E-14 |
| 19 | 0 | -6.72047E-06 | 3.20264E-09 | -2.3314E-11 | -6.19077E-14 |
| 22 | 0 | 1.72156E-05 | 4.25337E-09 | -7.2122E-12 | 4.76474E-15 |
| 23 | 0 | 8.65688E-06 | -3.14887E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.99888 | mm | 0.0255 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.0651 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
