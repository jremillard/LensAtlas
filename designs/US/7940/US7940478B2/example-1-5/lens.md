# Camera lens, 5 elements, 14.26 mm, f/2.92

- lens: US7940478B2/example-1-5
- source: US7940478B2
- example: Example 1-5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.26
- f_number: 2.92
- half_field_deg: 31.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus and method for
forming image using this imaging lens". It has 5 elements and 2 aspheric surfaces. The focal length
is 14.26 mm at f/2.92, with a half field of 31.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.06 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.352 | 0.9 | 1.6779 / 54.89 | element 1 |
| 2 | 4.8208 | 0.45 | air | asphere |
| 3 | 5.9177 | 1.85 | 1.816 / 46.62 | element 2 |
| 4 | 15.9734 | 0.35 | air |  |
| 5 | infinity | 1.95 | air |  |
| 6 | infinity | 1.6152 | air | stop |
| 7 | infinity | 1.6 | air |  |
| 8 | -4.6847 | 0.9 | 1.8081 / 22.76 | element 3 |
| 9 | -18.5193 | 3.04 | 1.816 / 46.62 | element 4 |
| 10 | -6.7523 | 0.2 | air |  |
| 11 | 19.5054 | 3.1 | 1.6691 / 55.42 | element 5 |
| 12 | -28.1863 | 8.0762 | air | asphere |
| 13 | infinity | 1 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 1.87 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.500311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.2502 | 3.2855E-03 | -1.1017E-04 | 6.2421E-06 | -1.6029E-07 |
| 12 | 2.4908 | 1.4959E-04 | -3.4328E-07 | 5.03E-09 | -5.9841E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.26 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4989 | mm | 0.00713 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.06 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
