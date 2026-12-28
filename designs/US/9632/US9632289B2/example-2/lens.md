# Camera lens, 14 elements, 51.53 mm, f/2.87

- lens: US9632289B2/example-2
- source: US9632289B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.53
- f_number: 2.87
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 14 elements and 3 aspheric surfaces. The focal length is 51.53 mm at f/2.87, with a half field
of 15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.1151 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 25.005 | 4.86 | 1.59522 / 67.74 | element 2 |
| 3 | -65.8502 | 0.1 | air |  |
| 4 | 23.7023 | 3.94 | 1.7433 / 49.33 | element 3, asphere |
| 5 | -477.1992 | 1.6 | air |  |
| 6 | -110.0872 | 1.1 | 1.73077 / 40.5 | element 4, asphere |
| 7 | 19.2308 | 2.51 | air | asphere |
| 8 | -48.4057 | 1.09 | 1.5168 / 64.2 | element 5 |
| 9 | 22.785 | 2.29 | 1.84666 / 23.78 | element 6 |
| 10 | 55.8224 | 9.06 | air |  |
| 11 | 67.2447 | 2.95 | 1.92286 / 20.88 | element 7 |
| 12 | -67.2447 | 2.67 | air |  |
| 13 | infinity | 12.78 | air | stop |
| 14 | -32.909 | 1.01 | 1.74077 / 27.79 | element 8 |
| 15 | 32.909 | 4.42 | 1.59522 / 67.74 | element 9 |
| 16 | -28.5899 | 0.1 | air |  |
| 17 | 68.8855 | 3.07 | 1.618 / 63.33 | element 10 |
| 18 | -68.8855 | 1.53 | air |  |
| 19 | 37.2563 | 3.05 | 1.72916 / 54.68 | element 11 |
| 20 | -869.7814 | 1.84 | air |  |
| 21 | -119.8966 | 1 | 1.69895 / 30.13 | element 12 |
| 22 | 24.2116 | 2.74 | air |  |
| 23 | -51.5043 | 1.2 | 1.51742 / 52.43 | element 13 |
| 24 | infinity | 1.5 | air |  |
| 25 | 285.7313 | 2.7 | 1.67003 / 47.23 | element 14 |
| 26 | -67.2064 | 1 | air |  |
| 27 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 28 | infinity | 22.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.9550665E-05 | -6.8722473E-07 | -3.4216443E-07 | -2.0714687E-08 | -7.9133616E-10 | 7.4199724E-11 | 1.6404159E-11 |
| 6 | 0 | 0 | 3.8721613E-05 | 0 | -5.6798317E-07 | 0 | 4.3724886E-09 | 0 |
| 7 | 0 | -2.1695965E-05 | 3.7014713E-05 | -5.305559E-07 | -2.7047951E-07 | -2.9885209E-08 | -8.6843351E-10 | 7.1600167E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 4 | 1.4930815E-12 | 1.1480296E-13 | -1.4297347E-14 | -3.1613586E-15 | -1.9504977E-16 | 3.5708148E-17 |
| 6 | -1.60159E-11 | 0 | 0 | 0 | 0 | 0 |
| 7 | 6.3709072E-11 | 6.4510163E-12 | -3.0394797E-13 | -9.3751903E-14 | -1.3885646E-14 | 1.7160695E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.53 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
