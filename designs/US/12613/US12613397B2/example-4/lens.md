# Camera lens, 14 elements, 56.64 mm, f/1.75

- lens: US12613397B2/example-4
- source: US12613397B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.64
- f_number: 1.75
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.64 mm at f/1.75, with a half field of
26.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1096.5023 | 1.7 | 1.51742 / 52.15 | element 1 |
| 2 | 52.3151 | 4.8664 | air |  |
| 3 | 62.108 | 3.4305 | 1.8485 / 43.79 | element 2 |
| 4 | 104.8268 | 14.01 | air |  |
| 5 | 48.0545 | 4.197 | 2.00069 / 25.46 | element 3 |
| 6 | 228.0475 | 0.3871 | air |  |
| 7 | 49.1446 | 4.6788 | 1.55032 / 75.5 | element 4 |
| 8 | -3799.0336 | 1.3 | 1.80518 / 25.46 | element 5 |
| 9 | 44.939 | 4.9441 | air |  |
| 10 | infinity | 8.2989 | air | stop |
| 11 | -58.3286 | 3.0277 | 1.69281 / 53.05 | element 6, asphere |
| 12 | -32.6714 | 0.6307 | air | asphere |
| 13 | -37.3652 | 1.3 | 1.5927 / 35.45 | element 7 |
| 14 | 21.0899 | 12.7255 | 1.55032 / 75.5 | element 8 |
| 15 | -23.9269 | 0.4305 | air |  |
| 16 | -23.4118 | 1.22 | 1.77047 / 29.74 | element 9 |
| 17 | 47.6054 | 7.3698 | 1.902 / 25.26 | element 10 |
| 18 | -37.4087 | 1.52 | air |  |
| 19 | 64.2565 | 8.42 | 1.8707 / 40.73 | element 11 |
| 20 | -49.9901 | 1.42 | 1.5927 / 35.45 | element 12 |
| 21 | 43.4897 | 5.7321 | air |  |
| 22 | -96.9619 | 1.3 | 1.48749 / 70.44 | element 13 |
| 23 | -2141.2354 | 4.2941 | air |  |
| 24 | -163.3806 | 2.8102 | 1.68948 / 31.02 | element 14, asphere |
| 25 | infinity | 17.706 | air | asphere |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.0895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.3641535E-05 | -2.9546451E-08 | -5.7345647E-12 | 2.0363526E-12 | -4.2390329E-14 | 4.0499865E-16 | -2.2513256E-18 |
| 12 | 0 | -6.2905831E-06 | 6.8842459E-09 | -7.235791E-10 | 1.1720443E-11 | -1.1915746E-13 | 7.5571521E-16 | -3.0142873E-18 |
| 24 | 0 | -3.4977238E-05 | 3.8381288E-08 | -2.6960417E-10 | 2.7617645E-12 | -1.8422371E-14 | 7.6680446E-17 | -1.891056E-19 |
| 25 | 0 | -2.9544177E-05 | 9.3948338E-09 | 3.1598791E-10 | -3.0810672E-12 | 1.8153363E-14 | -6.7194254E-17 | 1.5265477E-19 |

| surface | A18 | A20 |
|---|---|---|
| 11 | 6.8244314E-21 | -8.9257651E-24 |
| 12 | 6.9315309E-21 | -7.1626802E-24 |
| 24 | 2.5195062E-22 | -1.3863803E-25 |
| 25 | -1.9387623E-22 | 1.0518367E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.64 | mm | 0.227 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from surface 25, plane plates counted as thickness / index |  | 20.91 | mm | 0.0836 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, surface of
  the back focus.
