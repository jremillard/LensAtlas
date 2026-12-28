# Zoom lens, 13 elements, 9.225 to 17.55 mm, f/3.6 to 4.6

- lens: US8786956B2/example-4
- source: US8786956B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.6 to 4.6
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 13 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.6 to 4.6, with a half field of 49.54 to 31.64 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9.225 | 3.6 | 49.536 | 23.324 | 1.6 | 5.088 | 1.997187 |
| 2 | 12.728 | 4.031 | 40.355 | 11.212 | 3.861 | 7.819 | 1.996071 |
| 3 | 17.55 | 4.6 | 31.643 | 2.214 | 7.736 | 10.338 | 1.994803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.866 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 17.25 | 7.148 | air | asphere |
| 3 | -48.312 | 1.2 | 1.618 / 63.38 | element 2 |
| 4 | 16.295 | 3.62 | air |  |
| 5 | 27.915 | 3.486 | 1.72825 / 28.31 | element 3 |
| 6 | -167.542 | d6 | air |  |
| 7 | 19.775 | 0.9 | 1.84666 / 23.78 | element 4 |
| 8 | 10.918 | 2.285 | 1.59551 / 39.23 | element 5 |
| 9 | -36.732 | 2.867 | air |  |
| 10 | infinity | 3.121 | air | stop |
| 11 | -11.617 | 2.368 | 1.75211 / 25.05 | element 6 |
| 12 | 15.922 | 3.523 | 1.92286 / 20.88 | element 7 |
| 13 | -16.944 | 0.2 | air |  |
| 14 | 377.249 | 3.485 | 1.49699 / 81.47 | element 8 |
| 15 | -10.77 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | -21.579 | 0.2 | air |  |
| 17 | 43.274 | 0.8 | 1.90366 / 31.31 | element 10 |
| 18 | 12.509 | 4.209 | 1.49699 / 81.47 | element 11 |
| 19 | -33.711 | d19 | air |  |
| 20 | 102.175 | 0.8 | 1.48749 / 70.45 | element 12 |
| 21 | 33.685 | d21 | air |  |
| 22 | 44.306 | 2.223 | 1.58313 / 59.38 | element 13, asphere |
| 23 | -512.317 | 11 | air |  |
| 24 | infinity | 3 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.80764E-05 | -2.19432E-07 | 7.5158E-10 | -1.96686E-12 | 3.95921E-15 | -4.30564E-18 |
| 2 | 0 | 1.25436E-05 | -1.53983E-07 | -1.32273E-09 | 1.74663E-12 | 2.24454E-14 | -9.49444E-17 |
| 22 | 0 | -3.50645E-05 | 3.9787E-07 | -7.36462E-09 | 6.81525E-11 | -2.44075E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.634 | mm | 0.193 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
