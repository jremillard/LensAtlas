# Camera lens, 5 elements, 14.26 mm, f/2.83

- lens: US7940478B2/example-1-7
- source: US7940478B2
- example: Example 1-7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.26
- f_number: 2.83
- half_field_deg: 31.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus and method for
forming image using this imaging lens". It has 5 elements and 2 aspheric surfaces. The focal length
is 14.26 mm at f/2.83, with a half field of 31.04 degrees.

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
- Half field: 31.035 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0147 | 0.9 | 1.6779 / 54.89 | element 1 |
| 2 | 5.4694 | 0.9 | air | asphere |
| 3 | 7.6437 | 1.75 | 1.883 / 40.76 | element 2 |
| 4 | 30.8895 | 0.25 | air |  |
| 5 | infinity | 1.6 | air |  |
| 6 | infinity | 2.0676 | air | stop |
| 7 | infinity | 1.25 | air |  |
| 8 | -5.1623 | 0.95 | 1.8081 / 22.76 | element 3 |
| 9 | -14.4718 | 2.75 | 1.755 / 52.32 | element 4 |
| 10 | -6.7218 | 0.2 | air |  |
| 11 | 26.5149 | 2.85 | 1.59201 / 67.02 | element 5 |
| 12 | -18.8905 | 10.5324 | air | asphere |
| 13 | infinity | 1 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 1.87 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.544916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.4173 | -6.4702E-04 | -2.1283E-05 | -4.5161E-07 | -6.2922E-08 |
| 12 | 4.585 | 2.2637E-04 | 8.5167E-07 | 1.1963E-08 | 1.529E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.26 | mm | 0.057 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5145 | mm | 0.00713 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.035 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 0.544916): Bf printed 0.5145, but the spaces and TL = 32.01
  give 0.545 (calc 0.5449); misprint.
