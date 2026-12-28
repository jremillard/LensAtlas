# Camera lens, 11 elements, 16.31 mm, f/2.85

- lens: US11137584B2/example-4
- source: US11137584B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.31
- f_number: 2.85
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 16.31 mm at f/2.85, with a half field of
43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.002 | 1 | 1.53996 / 59.46 | element 1 |
| 2 | 16.985 | 5 | air |  |
| 3 | 30.003 | 1.24 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 9.994 | 7.32 | air | asphere |
| 5 | 17.447 | 1.78 | 1.72916 / 54.68 | element 3 |
| 6 | 82.763 | 3.77 | air |  |
| 7 | infinity | 2.02 | air | stop |
| 8 | 33.666 | 2.34 | 2.001 / 29.13 | element 4 |
| 9 | -16.184 | 0.89 | 1.72916 / 54.68 | element 5 |
| 10 | 49.244 | 1.19 | air |  |
| 11 | -36.872 | 2.2 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -11.65 | 0.2 | air | asphere |
| 13 | -11.747 | 0.92 | 1.85478 / 24.8 | element 7 |
| 14 | 18.542 | 5.16 | 1.59522 / 67.73 | element 8 |
| 15 | -13.493 | 1.89 | air |  |
| 16 | 169.998 | 3.38 | 1.883 / 40.76 | element 9 |
| 17 | -26.271 | 3.45 | air |  |
| 18 | -27.339 | 2.03 | 1.94595 / 17.98 | element 10 |
| 19 | -28.591 | 1.54 | 1.72047 / 34.71 | element 11 |
| 20 | -228.18 | 11.31 | air |  |
| 21 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.7810118E-04 | -2.034698E-06 | 1.8047583E-08 | -6.4340814E-11 |
| 4 | 0 | 1.8518681E-04 | -1.8777566E-06 | 1.5799399E-08 | -1.1582192E-11 |
| 11 | 0 | 1.8378468E-05 | -1.3460604E-07 | 8.9295461E-08 | -8.1424137E-10 |
| 12 | 0 | 1.5305562E-04 | -2.4296996E-07 | 7.3405038E-08 | -3.1757218E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.31 | mm | 0.0652 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.27 | mm | 0.0571 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
