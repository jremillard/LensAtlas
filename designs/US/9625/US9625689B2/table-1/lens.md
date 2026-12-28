# Camera lens, 15 elements, 28.5 mm, f/1.45

- lens: US9625689B2/table-1
- source: US9625689B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 1.45
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 15 elements and 2 aspheric surfaces.
The focal length is 28.5 mm at f/1.45, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.252 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 30.284 | 6.24 | air |  |
| 3 | 57.477 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 36.791 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 32.506 | 12.47 | air | asphere |
| 6 | 498.367 | 6.33 | 1.744 / 44.79 | element 4 |
| 7 | -54.7 | 1.3 | 1.52699 / 53 | element 5 |
| 8 | 320.562 | 0.2 | air |  |
| 9 | 84.738 | 5.36 | 1.74806 / 50 | element 6 |
| 10 | -139.358 | 5 | air |  |
| 11 | -75.418 | 1.3 | 1.48749 / 70.4 | element 7 |
| 12 | 53.719 | 2.98 | 1.834 / 37.16 | element 8 |
| 13 | 118.654 | 7.55 | air |  |
| 14 | 45.171 | 3.76 | 1.6968 / 55.52 | element 9 |
| 15 | 121.944 | 0.2 | air |  |
| 16 | 39.937 | 6.09 | 1.6968 / 55.52 | element 10 |
| 17 | -136.788 | 0.2 | air |  |
| 18 | 138.447 | 1.3 | 1.62004 / 36.3 | element 11 |
| 19 | 27.404 | 5 | air |  |
| 20 | infinity | 6.67 | air | stop |
| 21 | -22.64 | 1.3 | 1.78472 / 25.68 | element 12 |
| 22 | 65.85 | 5.67 | 1.7725 / 49.6 | element 13 |
| 23 | -59.294 | 1.14 | air | asphere |
| 24 | 256.664 | 6 | 1.741 / 52.67 | element 14 |
| 25 | -37.599 | 0.2 | air |  |
| 26 | -56.322 | 4.25 | 1.7725 / 49.61 | element 15 |
| 27 | -31.87 | 38.106066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.9571 | -6.54648E-08 | -1.07103E-09 | -2.03329E-12 |
| 23 | -20.4965 | 2.12065E-06 | 3.80233E-08 | -5.28645E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.11 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.8 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
