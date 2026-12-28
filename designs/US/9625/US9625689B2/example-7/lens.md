# Camera lens, 15 elements, 30.87 mm, f/1.45

- lens: US9625689B2/example-7
- source: US9625689B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.87
- f_number: 1.45
- half_field_deg: 35.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 15 elements and 2 aspheric surfaces.
The focal length is 30.87 mm at f/1.45, with a half field of 35.65 degrees.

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
- Half field: 35.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 30.057 | 11.01 | air |  |
| 3 | 296.733 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 47.966 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 42.169 | 7.57 | air | asphere |
| 6 | -26631 | 6.84 | 1.744 / 44.78 | element 4 |
| 7 | -46.891 | 1.3 | 1.52599 / 53.31 | element 5 |
| 8 | -139.643 | 0.2 | air |  |
| 9 | 63.943 | 5.5 | 1.74806 / 50 | element 6 |
| 10 | 5875.968 | 5.1 | air |  |
| 11 | -80.793 | 1.3 | 1.48749 / 70.4 | element 7 |
| 12 | 51.576 | 3.05 | 1.834 / 37.16 | element 8 |
| 13 | 111.029 | 6.39 | air |  |
| 14 | 39.561 | 4.26 | 1.6968 / 55.52 | element 9 |
| 15 | 122.864 | 0.2 | air |  |
| 16 | 38.831 | 6.04 | 1.6968 / 55.52 | element 10 |
| 17 | -152.489 | 0.2 | air |  |
| 18 | 214.322 | 1.45 | 1.61266 / 44.46 | element 11 |
| 19 | 24.78 | 5 | air |  |
| 20 | infinity | 5.07 | air | stop |
| 21 | -23.877 | 1.3 | 1.78472 / 25.68 | element 12 |
| 22 | 40.125 | 6 | 1.7725 / 49.6 | element 13 |
| 23 | -68.316 | 2.73 | air | asphere |
| 24 | 270.446 | 6 | 1.755 / 52.31 | element 14 |
| 25 | -43.519 | 0.2 | air |  |
| 26 | -92.358 | 5.31 | 1.7725 / 49.61 | element 15 |
| 27 | -35.52 | 38.319551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1.6789 | -4.8179E-07 | -9.7831E-10 | 1.7375E-13 |
| 23 | -31.5232 | 1.7006E-06 | 4.1941E-08 | -5.8962E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.87 | mm | 0.123 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.32 | mm | 0.153 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.65 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
