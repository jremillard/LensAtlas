# Camera lens, 17 elements, 24.8 mm, f/3.69

- lens: US11314066B2/example-9
- source: US11314066B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.8
- f_number: 3.69
- half_field_deg: 42.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 17 elements and 4
aspheric surfaces. The focal length is 24.8 mm at f/3.69, with a half field of 42.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3442.9453 | 2 | 2.001 / 29.12 | element 1 |
| 2 | 67.9723 | 9.758 | 1.59319 / 67.9 | element 2 |
| 3 | -152.3923 | 0.2 | air |  |
| 4 | 58.4962 | 5.618 | 1.816 / 46.59 | element 3 |
| 5 | 401.1678 | 2 | air |  |
| 6 | -290.9507 | 1.4 | 1.883 / 40.66 | element 4, asphere |
| 7 | 23.95 | 5.968 | air |  |
| 8 | -85.0139 | 1.2 | 1.83481 / 42.73 | element 5 |
| 9 | -120.7468 | 5.617 | 1.84666 / 23.8 | element 6 |
| 10 | -22.1853 | 1.2 | 1.816 / 46.59 | element 7 |
| 11 | -285.7763 | 40.184 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 43.7782 | 3.108 | 1.6968 / 55.52 | element 8 |
| 14 | 471.1855 | 0.2 | air |  |
| 15 | 32.7556 | 1 | 1.83481 / 42.73 | element 9 |
| 16 | 21.7787 | 4.328 | 1.59319 / 67.9 | element 10 |
| 17 | 90.7958 | 0.2 | air |  |
| 18 | 34.8267 | 4.022 | 1.58144 / 40.98 | element 11 |
| 19 | -155.1147 | 2.003 | air |  |
| 20 | -30.217 | 1.817 | 1.902 / 25.26 | element 12, asphere |
| 21 | -25.8045 | 0.2 | air |  |
| 22 | -168.2619 | 1 | 1.90366 / 31.27 | element 13 |
| 23 | 32.2596 | 10.844 | air |  |
| 24 | 38.3747 | 4.859 | 1.497 / 81.73 | element 14 |
| 25 | -32.437 | 1 | 2.00069 / 25.46 | element 15 |
| 26 | -70.7616 | 15.034 | air |  |
| 27 | -63.4136 | 3.063 | 1.56732 / 42.58 | element 16 |
| 28 | -25.4716 | 9.603 | air | asphere |
| 29 | -40.3736 | 1.5 | 1.816 / 46.59 | element 17, asphere |
| 30 | 223.1585 | 13.254055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.1299E-06 | -1.48448E-09 | 2.59485E-12 | -2.03608E-15 |
| 20 | 0 | -1.25538E-05 | 2.12431E-08 | -1.3533E-10 | 4.53472E-13 |
| 28 | 0 | 2.57266E-05 | 5.03605E-08 | -2.10329E-10 | 3.9869E-13 |
| 29 | 0 | 1.2311E-05 | 2.00664E-08 | -1.99371E-10 | 2.96093E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.8 | mm | 0.0992 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.25 | mm | 0.053 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.66 deg | 20.3 | mm | 0.406 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
