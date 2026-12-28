# Camera lens, 5 elements, 36.05 mm, f/2.91

- lens: US8867146B2/example-3
- source: US8867146B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 2.91
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 36.05 mm at f/2.91, with a half field of 31.5 degrees.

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
- Half field: 31.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.2747 | 2.1 | 1.6779 / 54.89 | element 1 |
| 2 | 14.111 | 2 | air | asphere |
| 3 | 19.7895 | 2.65 | 1.883 / 40.76 | element 2 |
| 4 | 79.4375 | 0.7 | air |  |
| 5 | infinity | 3.6 | air |  |
| 6 | infinity | 4.2323 | air | stop |
| 7 | infinity | 3.27 | air |  |
| 8 | -11.4798 | 1.95 | 1.8081 / 22.76 | element 3 |
| 9 | -26.9229 | 5.3 | 1.755 / 52.32 | element 4 |
| 10 | -14.6124 | 0.2 | air |  |
| 11 | 147.415 | 4.5 | 1.59319 / 67.87 | element 5 |
| 12 | -34.8052 | 37.6932 | air | asphere |
| 13 | infinity | 2.11 | 1.5168 / 64.11 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.2287 | -6.284E-05 | -1.0445E-06 | 1.1115E-08 | -2.0188E-10 |
| 12 | -5.4403 | -6.148E-06 | 2.4888E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.495 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.08 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, refractive
  indices, Abbe numbers.
