# Wide-angle lens, 10 elements, 16.33 mm, f/2.8

- lens: US11137584B2/example-5
- source: US11137584B2
- example: Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.33
- f_number: 2.8
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 3 aspheric surfaces. The focal length is 16.33 mm at f/2.8, with a half field of
45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.023 | 0.99 | 1.56384 / 60.67 | element 1 |
| 2 | 8.57 | 2.81 | air |  |
| 3 | 13.741 | 1 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 9.846 | 4.64 | air | asphere |
| 5 | 16.783 | 1.99 | 1.741 / 52.64 | element 3 |
| 6 | 41.279 | 3.75 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 49.014 | 2.79 | 1.883 / 39.22 | element 4 |
| 9 | -11.838 | 1.01 | 1.54814 / 45.78 | element 5 |
| 10 | 88.794 | 1.51 | air |  |
| 11 | -16.37 | 2.16 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -10.027 | 0.11 | air |  |
| 13 | -11.061 | 0.99 | 1.68893 / 31.07 | element 7 |
| 14 | 25.915 | 5.3 | 1.64 / 60.08 | element 8 |
| 15 | -12.695 | 3.16 | air |  |
| 16 | 111.029 | 3.11 | 1.6516 / 58.55 | element 9 |
| 17 | -31.109 | 2.11 | air |  |
| 18 | -22.014 | 1.24 | 1.71736 / 29.52 | element 10 |
| 19 | -85.882 | 11.31 | air |  |
| 20 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.7325805E-04 | 1.6383675E-06 | -1.9275738E-08 | -1.1710974E-11 |
| 4 | 0 | -2.4963089E-04 | 3.4939765E-08 | -9.4399118E-09 | -3.7275476E-10 |
| 11 | 0 | -2.1752532E-04 | -8.7320227E-07 | -2.5027984E-08 | 3.1036295E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.33 | mm | 0.0653 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.18 | mm | 0.0567 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
