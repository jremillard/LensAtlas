# Camera lens, 5 elements, 36.2 mm, f/2.95

- lens: US8867146B2/table-1
- source: US8867146B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 2.95
- half_field_deg: 31.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 5 elements and 2 aspheric surfaces.
The focal length is 36.2 mm at f/2.95, with a half field of 31.34 degrees.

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
- Half field: 31.335 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.2544 | 2.2 | 1.6779 / 54.89 | element 1, conic |
| 2 | 11.6621 | 1.35 | air | asphere |
| 3 | 16.4363 | 2.45 | 1.883 / 40.76 | element 2 |
| 4 | 46.2388 | 0.6 | air |  |
| 5 | infinity | 2.6 | air |  |
| 6 | infinity | 4.0423 | air | stop |
| 7 | infinity | 3.1 | air |  |
| 8 | -10.8832 | 1.8 | 1.8081 / 22.76 | element 3 |
| 9 | -24.2875 | 5 | 1.755 / 52.32 | element 4 |
| 10 | -13.2442 | 0.2 | air |  |
| 11 | 87.6191 | 4.55 | 1.59319 / 67.87 | element 5 |
| 12 | -46.9312 | 36.4934 | air | asphere |
| 13 | infinity | 2 | 1.5168 / 64.1 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.6856 | 0 | 0 | 0 | 0 |
| 2 | 0.6736 | -6.8586E-05 | -9.4226E-07 | 7.6823E-09 | -2.6651E-10 |
| 12 | 6.9227 | 2.0738E-05 | 1.914E-09 | 2.2006E-10 | -2.5793E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 39.49 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.335 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
