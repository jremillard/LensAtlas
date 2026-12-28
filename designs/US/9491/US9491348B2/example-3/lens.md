# Camera lens, 8 elements, 55.01 mm, f/1.85

- lens: US9491348B2/example-3
- source: US9491348B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.01
- f_number: 1.85
- half_field_deg: 21.53
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 5 aspheric surfaces. The focal length is 55.01 mm at f/1.85, with a half field of 21.53
degrees.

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
- Half field: 21.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.195 | 2.79 | 1.64769 / 33.8 | element 1 |
| 2 | 45.156 | 7.36 | 1.8042 / 46.5 | element 2 |
| 3 | -55.531 | 0.4 | air |  |
| 4 | 32.741 | 1.6 | 1.846663 / 23.8 | element 3 |
| 5 | 23.041 | 5.78 | 1.772501 / 49.5 | element 4 |
| 6 | 141.877 | 3.5 | air | asphere |
| 7 | infinity | 3.4 | air | stop |
| 8 | 288.225 | 1 | 1.58913 / 61.3 | element 5, asphere |
| 9 | 20.502 | 3.48 | air | asphere |
| 10 | 32.121 | 2.56 | 1.945945 / 18 | element 6 |
| 11 | 38.58 | 10.23 | air |  |
| 12 | 50.57 | 10 | 1.618806 / 63.9 | element 7, asphere |
| 13 | -40.06 | 12.08 | air | asphere |
| 14 | -20.507 | 1.2 | 1.92286 / 20.9 | element 8 |
| 15 | -39.587 | 11.61 | air |  |
| 16 | infinity | 2 | 1.516798 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.33072E-06 | -4.88693E-09 | 2.62169E-11 | -4.08685E-14 |
| 8 | 0 | -8.376E-06 | 2.75129E-08 | -4.52202E-11 | -3.14848E-14 |
| 9 | 0 | -1.17002E-05 | 2.97673E-08 | -1.19407E-10 | 1.62932E-13 |
| 12 | 0 | 2.99609E-06 | -1.94234E-08 | 1.08119E-10 | -6.31321E-13 |
| 13 | 0 | -1.36175E-06 | -4.43648E-08 | 2.16698E-10 | -7.93153E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.01 | mm | 0.22 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
