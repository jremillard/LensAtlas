# Camera lens, 15 elements, 27.99 mm, f/1.45

- lens: US9625689B2/example-2
- source: US9625689B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.99
- f_number: 1.45
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 15 elements and 2 aspheric surfaces.
The focal length is 27.99 mm at f/1.45, with a half field of 38.35 degrees.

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
- Half field: 38.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.583 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 30.054 | 6.93 | air |  |
| 3 | 68.341 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 36.441 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 33.585 | 12.5 | air | asphere |
| 6 | -176.482 | 3.98 | 1.744 / 44.79 | element 4 |
| 7 | -61.111 | 1.3 | 1.52599 / 53.31 | element 5 |
| 8 | -288.957 | 0.2 | air |  |
| 9 | 150.265 | 5.5 | 1.74806 / 50 | element 6 |
| 10 | -78.414 | 5 | air |  |
| 11 | -63.966 | 1.3 | 1.48749 / 70.4 | element 7 |
| 12 | 68.577 | 2.82 | 1.834 / 37.16 | element 8 |
| 13 | 186.927 | 7.81 | air |  |
| 14 | 39.297 | 4.23 | 1.6968 / 55.52 | element 9 |
| 15 | 103.599 | 0.2 | air |  |
| 16 | 39.021 | 6.42 | 1.6968 / 55.52 | element 10 |
| 17 | -148.831 | 0.2 | air |  |
| 18 | 113.771 | 1.3 | 1.61266 / 44.46 | element 11 |
| 19 | 26.212 | 5 | air |  |
| 20 | infinity | 7.01 | air | stop |
| 21 | -22.122 | 1.3 | 1.78472 / 25.68 | element 12 |
| 22 | 49.85 | 5.35 | 1.7725 / 49.6 | element 13 |
| 23 | -53.784 | 1.79 | air | asphere |
| 24 | 407.632 | 6 | 1.755 / 52.31 | element 14 |
| 25 | -36.823 | 0.2 | air |  |
| 26 | -51.964 | 4.18 | 1.7725 / 49.61 | element 15 |
| 27 | -31.344 | 38.118181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.984 | 8.67227E-07 | -2.6224E-10 | -1.5884E-12 |
| 23 | -20.8758 | -9.08714E-07 | 5.51987E-08 | -7.9705E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.99 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.12 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.35 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
