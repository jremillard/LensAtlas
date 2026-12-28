# Camera lens, 12 elements, 48.251 mm, f/1.86

- lens: US12326610B2/example-5
- source: US12326610B2
- example: Example 5, TABLE-US-00029 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.251
- f_number: 1.86
- half_field_deg: 24.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 12 elements and 6 aspheric
surfaces. The focal length is 48.251 mm at f/1.86, with a half field of 24.14 degrees.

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
- Half field: 24.1389 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.6669 | 5.9145 | 1.87383 / 28.2 | element 1 |
| 2 | 89.3248 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 89.3248 | 1.2 | 1.56476 / 44.3 | element 3 |
| 4 | 18.2021 | 12.1199 | air |  |
| 5 | -24.3525 | 1.2 | 1.6355 / 33 | element 4 |
| 6 | 26.7755 | 0.01 | 1.56732 / 42.8 | element 5 |
| 7 | 26.7755 | 7.53 | 1.61871 / 62.6 | element 6 |
| 8 | -48.9358 | 0.738 | air |  |
| 9 | infinity | 2.87 | air | stop |
| 10 | 44.1339 | 7.8527 | 1.59282 / 68.6 | element 7 |
| 11 | -49.0589 | 0.3 | air |  |
| 12 | 125.878 | 4.6108 | 1.5157 / 55.8 | element 8, asphere |
| 13 | -52.7944 | 1.8 | air | asphere |
| 14 | -158.7794 | 4.0226 | 1.51607 / 56.3 | element 9, asphere |
| 15 | 53.8092 | 15.2361 | air | asphere |
| 16 | -66.8638 | 5 | 1.5157 / 55.8 | element 10, asphere |
| 17 | -32.4883 | 3.4679 | air | asphere |
| 18 | -74.0713 | 3.6069 | 1.79788 / 47 | element 11 |
| 19 | -38.6479 | 6.3104 | air |  |
| 20 | -24.659 | 1.2 | 1.61615 / 34.6 | element 12 |
| 21 | -86.8721 | 12.9 | air |  |
| 22 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -6.37727E-06 | -1.76312E-09 | 3.35755E-11 | -5.80543E-14 |
| 13 | 0 | 1E-05 | 3.57664E-09 | 0 | 0 |
| 14 | 0 | 4.63373E-05 | -1.36197E-07 | 2.81755E-10 | -2.83756E-13 |
| 15 | -1.42129 | 5.75463E-05 | -1.26605E-07 | 2.08207E-10 | 0 |
| 16 | 0 | 4.02715E-05 | -1.74585E-08 | -6.66628E-11 | 0 |
| 17 | 0 | 2.94254E-05 | -8.09409E-09 | -2.80268E-11 | -1.55405E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.2513 | mm | 0.193 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.1389 deg | 21.0586 | mm | 0.421 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
