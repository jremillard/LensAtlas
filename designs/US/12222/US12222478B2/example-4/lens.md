# Zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.07

- lens: US12222478B2/example-4
- source: US12222478B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 29.1
- f_number: 4.07
- half_field_deg: 57.89 to 33.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 12 elements and 4 aspheric surfaces. The focal length is
14.42 to 29.1 mm at f/4.07, with a half field of 57.89 to 33.99 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 4.073 | 57.894 | 33.229 | 2.125 | 2 | 8.5 | 14.998309 |
| 2 | 20 | 4.072 | 45.801 | 16.105 | 2.115 | 2.982 | 5.069 | 23.092549 |
| 3 | 29.1 | 4.066 | 33.994 | 1.5 | 2.279 | 4.774 | 3.922 | 30.399423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.6299 | 3 | 1.68348 / 54.8 | element 1 |
| 2 | 15.6707 | 4.579 | air | asphere |
| 3 | 28.3714 | 2.9 | 1.68348 / 54.8 | element 2 |
| 4 | 21.1217 | 12.704 | air | asphere |
| 5 | -37.5549 | 1.9 | 1.68348 / 54.8 | element 3 |
| 6 | 88.7538 | 0.1 | air |  |
| 7 | 98.4709 | 5.412 | 1.86109 / 34.82 | element 4 |
| 8 | -53.5809 | d8 | air |  |
| 9 | 20.4942 | 4.232 | 1.59349 / 67 | element 5 |
| 10 | 164.2419 | 3.859 | air |  |
| 11 | 16.6996 | 1.2 | 1.883 / 40.66 | element 6 |
| 12 | 8.6895 | 4.536 | 1.52748 / 56 | element 7 |
| 13 | 180.5156 | 2.5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -357.3526 | 1.1 | 1.816 / 46.59 | element 8 |
| 16 | 14.5973 | 3.507 | 1.49782 / 82.57 | element 9 |
| 17 | -561.4574 | 1.192 | air | asphere |
| 18 | 36.9758 | 6.029 | 1.49782 / 82.57 | element 10 |
| 19 | -12.8551 | d19 | air |  |
| 20 | -20.0563 | 1 | 1.55199 / 62.6 | element 11 |
| 21 | 48.7452 | d21 | air |  |
| 22 | -64.1291 | 1.2 | 1.5168 / 63.88 | element 12 |
| 23 | -53.1851 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | -9.16E-07 | 3E-08 | -1.16E-10 | 1.53E-13 | 0 |
| 4 | -1 | 3.15E-05 | -2.15E-08 | 4.46E-10 | -1.1E-12 | 2.22E-15 |
| 17 | 0 | 5.91E-05 | 1.04E-07 | 3.02E-09 | -4.09E-11 | 0 |
| 23 | 0 | 3.06E-05 | 2.73E-08 | -4.72E-11 | 7.08E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.894 deg, position 1 | 20.5 | mm | 0.41 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.093 | mm | 0.0924 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.801 deg, position 2 | 20.5 | mm | 0.41 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.403 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.994 deg, position 3 | 20.5 | mm | 0.41 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
