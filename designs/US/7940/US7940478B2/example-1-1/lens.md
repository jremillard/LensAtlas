# Camera lens, 5 elements, 14.26 mm, f/2.83

- lens: US7940478B2/example-1-1
- source: US7940478B2
- example: Example 1-1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.26
- f_number: 2.83
- half_field_deg: 31.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus and method for
forming image using this imaging lens". It has 5 elements and 2 aspheric surfaces. The focal length
is 14.26 mm at f/2.83, with a half field of 31.06 degrees.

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
| 1 | 12.554 | 0.9 | 1.6779 / 54.89 | element 1 |
| 2 | 5.12 | 0.8 | air | asphere |
| 3 | 7.2279 | 1.9 | 1.883 / 40.76 | element 2 |
| 4 | 25.2952 | 0.8 | air |  |
| 5 | infinity | 1.4 | air |  |
| 6 | infinity | 1.8514 | air | stop |
| 7 | infinity | 1 | air |  |
| 8 | -5.1593 | 0.9 | 1.8081 / 22.76 | element 3 |
| 9 | -15.0968 | 2.65 | 1.755 / 52.32 | element 4 |
| 10 | -6.5278 | 0.2 | air |  |
| 11 | 25.0474 | 2.7 | 1.58913 / 61.16 | element 5 |
| 12 | -19.8008 | 10.4286 | air | asphere |
| 13 | infinity | 1 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 1.87 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.505627 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.0048 | -3.5496E-04 | -1.3835E-05 | -6.4411E-08 | -2.8213E-08 |
| 12 | 4.2781 | 2.1953E-04 | -1.058E-07 | 2.9574E-08 | -2.6872E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.26 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5058 | mm | 0.00713 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.06 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
