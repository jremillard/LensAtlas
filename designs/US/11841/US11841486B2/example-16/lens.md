# Camera lens, 15 elements, 33.489 mm, f/1.03

- lens: US11841486B2/example-16
- source: US11841486B2
- example: Example 16, TABLE-US-00058 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.489
- f_number: 1.03
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements and 2 aspheric surfaces. The focal length is 33.489 mm at f/1.03, with a half field of
23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -297.13714 | 7.166 | 1.8707 / 40.73 | element 1 |
| 2 | -85.86719 | 1 | air |  |
| 3 | -73.16221 | 2 | 1.74077 / 27.79 | element 2 |
| 4 | 42.66024 | 7.413 | air |  |
| 5 | 392.24356 | 6.462 | 1.8707 / 40.73 | element 3 |
| 6 | -146.0192 | 4 | air |  |
| 7 | -66.16556 | 1.86 | 1.72825 / 28.46 | element 4 |
| 8 | 51.18899 | 11.866 | 2.1042 / 17.02 | element 5 |
| 9 | -245.64485 | 0.2 | air |  |
| 10 | 77.22649 | 15.828 | 1.883 / 40.8 | element 6 |
| 11 | -47.49919 | 2.02 | 1.98613 / 16.48 | element 7 |
| 12 | -198.94323 | 6.714 | air |  |
| 13 | 55.79899 | 6 | 1.92286 / 20.88 | element 8 |
| 14 | 1076.94076 | 0.25 | air |  |
| 15 | 30.39757 | 10.286 | 1.5941 / 60.47 | element 9 |
| 16 | -49.75521 | 1.55 | 1.92286 / 20.88 | element 10 |
| 17 | 20.04359 | 5.5 | air |  |
| 18 | infinity | 5.642 | air | stop |
| 19 | -22.24985 | 1.51 | 1.5927 / 35.31 | element 11 |
| 20 | 30.4445 | 8.452 | 1.90043 / 37.37 | element 12 |
| 21 | -37.69952 | 0.27 | air |  |
| 22 | 87.14518 | 3.5 | 1.83481 / 42.72 | element 13, asphere |
| 23 | -62.14252 | 2 | air | asphere |
| 24 | -134.06447 | 3.01 | 1.64 / 60.08 | element 14 |
| 25 | -34.88724 | 1 | 1.65412 / 39.68 | element 15 |
| 26 | -129.28425 | 12.064 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -5.8591082E-06 | 8.0450854E-09 | -1.8982768E-10 | 6.8830323E-13 | -2.8216339E-15 |
| 23 | 0 | 2.887281E-06 | -1.4218337E-08 | 4.2017521E-11 | -2.596832E-13 | -1.0662872E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.489 | mm | 0.134 | printed | TABLE-US-00058 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
