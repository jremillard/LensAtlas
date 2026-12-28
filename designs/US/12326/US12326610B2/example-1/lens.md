# Camera lens, 10 elements, 48.254 mm, f/1.86

- lens: US12326610B2/example-1
- source: US12326610B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.254
- f_number: 1.86
- half_field_deg: 24.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 10 elements and 6 aspheric
surfaces. The focal length is 48.254 mm at f/1.86, with a half field of 24.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1432 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.4274 | 5.523 | 1.85996 / 30.5 | element 1 |
| 2 | 94.1939 | 0.3 | air |  |
| 3 | 43.2106 | 1.2 | 1.497 / 81.6 | element 2 |
| 4 | 18.2117 | 15.5101 | air |  |
| 5 | -25.8213 | 1.2 | 1.65794 / 31.1 | element 3 |
| 6 | 27.1566 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 27.1566 | 7.53 | 1.59269 / 65.3 | element 5 |
| 8 | -56.6176 | 0.738 | air |  |
| 9 | infinity | 2.87 | air | stop |
| 10 | 48.0849 | 8.0445 | 1.59282 / 68.6 | element 6 |
| 11 | -47.1784 | 0.3 | air |  |
| 12 | 72.8346 | 5.1115 | 1.5157 / 55.8 | element 7, asphere |
| 13 | -66.2629 | 1.8 | air | asphere |
| 14 | 33.7007 | 2 | 1.51607 / 56.3 | element 8, asphere |
| 15 | 16.818 | 12.8959 | air | asphere |
| 16 | 286.1473 | 6.2658 | 1.5157 / 55.8 | element 9, asphere |
| 17 | -34.8352 | 12.5012 | air | asphere |
| 18 | -20.1245 | 1.2 | 1.54157 / 51.7 | element 10 |
| 19 | -54.8364 | 12.9 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -4.36516E-06 | 4.2794E-09 | -1.3168E-11 | -1.14476E-15 |
| 13 | 0 | 8.55335E-06 | -3.38027E-09 | 0 | 0 |
| 14 | 0 | -3.20814E-05 | 3.0404E-08 | -9.83934E-12 | 0 |
| 15 | -1.42129 | -2.12498E-08 | 8.60734E-09 | 2.95476E-11 | 0 |
| 16 | 0 | 3.3529E-05 | -1.49631E-08 | -2.39445E-12 | 0 |
| 17 | 0 | 1.74131E-05 | -1.58208E-08 | 3.47625E-11 | -1.23868E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.2535 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.1432 deg | 21.3629 | mm | 0.427 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
