# Camera lens, 10 elements, 16.48 mm, f/2.88

- lens: US11137584B2/example-3
- source: US11137584B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 2.88
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 16.48 mm at f/2.88, with a half field of
44.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.356 | 1 | 1.53996 / 59.73 | element 1 |
| 2 | 17.01 | 5 | air |  |
| 3 | 29.98 | 1.25 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 9.975 | 5.7 | air | asphere |
| 5 | 17.372 | 1.66 | 1.72916 / 54.68 | element 3 |
| 6 | 48.583 | 4.86 | air |  |
| 7 | infinity | 2.39 | air | stop |
| 8 | 27.246 | 2.56 | 2.00069 / 25.46 | element 4 |
| 9 | -14.909 | 0.64 | 1.72047 / 34.71 | element 5 |
| 10 | 33.642 | 0.83 | air |  |
| 11 | -25.261 | 1.69 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -11.86 | 0.2 | air | asphere |
| 13 | -12.204 | 0.85 | 1.84666 / 23.78 | element 7 |
| 14 | 21.022 | 4.72 | 1.72916 / 54.68 | element 8 |
| 15 | -14.562 | 3.34 | air |  |
| 16 | 174.9 | 3.16 | 1.83481 / 42.74 | element 9 |
| 17 | -35.411 | 4.27 | air |  |
| 18 | -22.728 | 1.32 | 1.85478 / 24.8 | element 10 |
| 19 | -42.023 | 11.1 | air |  |
| 20 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.0475055E-04 | -2.8858581E-06 | 2.6924719E-08 | -1.1080869E-10 |
| 4 | 0 | 2.2955992E-04 | -2.8272217E-06 | 2.6938117E-08 | -1.4157104E-10 |
| 11 | 0 | 1.9239198E-05 | 3.6727167E-07 | 1.5572212E-07 | -1.0598583E-09 |
| 12 | 0 | 1.4097228E-04 | 5.1002854E-07 | 1.3065139E-07 | -2.3152786E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.08 | mm | 0.0563 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
