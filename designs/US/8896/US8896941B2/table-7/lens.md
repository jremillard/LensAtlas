# Camera lens, 5 elements, 23.65 mm, f/2.92

- lens: US8896941B2/table-7
- source: US8896941B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.65
- f_number: 2.92
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Image capturing lens, optical apparatus having
same, and method for manufacturing image-capturing lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 23.65 mm at f/2.92, with a half field of 31.25 degrees.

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
- Half field: 31.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.2362 | 2.16 | 1.6779 / 54.89 | element 1 |
| 2 | 8.9464 | 1 | air | asphere |
| 3 | 12.5597 | 3.23 | 1.883 / 40.76 | element 2 |
| 4 | 47.0545 | 0.41 | air |  |
| 5 | infinity | 2.9 | air |  |
| 6 | infinity | 3.38 | air | stop |
| 7 | infinity | 2.07 | air |  |
| 8 | -8.6712 | 1.63 | 1.8081 / 22.76 | element 3 |
| 9 | -25.1262 | 4.77 | 1.755 / 52.32 | element 4 |
| 10 | -11.1163 | 0.33 | air |  |
| 11 | 38.1602 | 4.88 | 1.59201 / 67.02 | element 5 |
| 12 | -34.3949 | 12.8065 | air | asphere |
| 13 | infinity | 0.83 | 1.51633 / 64.14 |  |
| 14 | infinity | 7.63 | air |  |
| 15 | infinity | 3.1 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 1.16 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.7327 | -2.0039E-04 | -3.5129E-06 | 2.5209E-08 | -2.8849E-09 |
| 12 | -20 | -3.1738E-05 | 3.5586E-07 | -1.6131E-09 | 3.2862E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.65 | mm | 0.0946 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.25 deg | 14.1 | mm | 0.282 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
