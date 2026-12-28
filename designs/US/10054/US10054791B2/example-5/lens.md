# Wide-angle lens, 6 elements, 3.343 mm, f/2.27

- lens: US10054791B2/example-5
- source: US10054791B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.343
- f_number: 2.27
- half_field_deg: 62.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 4 aspheric surfaces. The focal length is 3.343 mm at f/2.27, with a half field of
62.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3673 | 1.0199 | 1.6935 / 53.2 | element 1 |
| 2 | 3.1247 | 2.1266 | air |  |
| 3 | -19.7727 | 1.9732 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.0515 | 1.6799 | air | asphere |
| 5 | infinity | 0.2524 | air | stop |
| 6 | 45.371 | 0.9487 | 1.84666 / 23.78 | element 3 |
| 7 | 12.3515 | 1.7098 | air |  |
| 8 | 12.9401 | 2.0401 | 1.8061 / 40.93 | element 4, asphere |
| 9 | -7.7675 | 0.1549 | air | asphere |
| 10 | 8.4761 | 3.3422 | 1.61881 / 63.85 | element 5 |
| 11 | -5.0533 | 0.2997 | air |  |
| 12 | -4.2261 | 0.7999 | 1.95906 / 17.47 | element 6 |
| 13 | -17.0894 | 4.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 3.9934146 | -2.011117E-04 | -1.1266814E-04 | 3.434522E-05 | -2.4796008E-06 | -1.2073443E-07 | 3.7833736E-08 |
| 4 | -3.5862638 | -1.8820563E-04 | 3.1690949E-05 | 8.8245332E-06 | -6.8754544E-07 | -3.3955914E-07 | 1.0008518E-07 |
| 8 | -3.8404148 | 3.0012683E-04 | -9.0452106E-05 | -1.0920471E-06 | -1.2564167E-06 | -7.9045891E-08 | -5.6169679E-08 |
| 9 | -1.11058901 | -9.2440788E-05 | -6.1338505E-05 | -2.0351419E-07 | -7.6947124E-07 | -1.748542E-08 | -9.8143615E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3434 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.51 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
