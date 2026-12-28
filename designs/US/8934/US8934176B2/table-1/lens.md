# Camera lens, 10 elements, 10.3 mm, f/3.31

- lens: US8934176B2/table-1
- source: US8934176B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 3.31
- half_field_deg: 38.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 10.3
mm at f/3.31, with a half field of 38.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.79 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6779 | 1.3 | 1.85135 / 40.1 | element 1 |
| 2 | 7.8525 | 7.25 | air | asphere |
| 3 | -94.6821 | 1 | 1.83481 / 42.72 | element 2 |
| 4 | 34.1506 | 0.31 | air |  |
| 5 | 18.6651 | 2.51 | 1.86074 / 23.06 | element 3 |
| 6 | 78.9142 | 23.502 | air |  |
| 7 | 18.1125 | 1.3 | 1.83441 / 37.28 | element 4, asphere |
| 8 | 12.2772 | 1.76 | 1.59319 / 67.87 | element 5 |
| 9 | -2494.0282 | 3.9922 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 23.3375 | 1.67 | 1.744 / 44.78 | element 6 |
| 12 | -19.5626 | 1 | 1.6727 / 32.11 | element 7 |
| 13 | -219.6865 | 2.59 | air |  |
| 14 | 106.9379 | 1.53 | 1.80486 / 24.73 | element 8 |
| 15 | 28.0039 | 1.36 | air |  |
| 16 | 352.0524 | 0.83 | 1.79952 / 42.24 | element 9 |
| 17 | 10.0128 | 2.17 | 1.6935 / 53.2 | element 10 |
| 18 | -38.1016 | 18.729319 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.354 | 1.2719E-05 | 5.3251E-07 | -4.7392E-09 | 4.5963E-11 |
| 7 | -2.0893 | 3.0467E-05 | 9.8555E-08 | -1.0556E-08 | 2.2926E-10 |
| 18 | 0 | 6.6102E-05 | 5.9125E-08 | 3.8159E-08 | -1.1681E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.7255 | mm | 0.0749 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.79 deg | 7.962 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
