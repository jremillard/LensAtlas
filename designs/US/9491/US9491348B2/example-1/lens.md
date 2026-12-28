# Camera lens, 7 elements, 53.61 mm, f/1.86

- lens: US9491348B2/example-1
- source: US9491348B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.61
- f_number: 1.86
- half_field_deg: 22.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 5 aspheric surfaces. The focal length is 53.61 mm at f/1.86, with a half field of 22.15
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
- Half field: 22.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.604 | 3.78 | 1.58144 / 40.9 | element 1 |
| 2 | 40.397 | 7.54 | 1.72916 / 54.7 | element 2 |
| 3 | -58.437 | 0.4 | air |  |
| 4 | 32.361 | 1.6 | 1.846663 / 23.8 | element 3 |
| 5 | 23.982 | 5.44 | 1.768015 / 49.2 | element 4 |
| 6 | 127.461 | 2.78 | air | asphere |
| 7 | infinity | 2.81 | air | stop |
| 8 | 229.883 | 1 | 1.487489 / 70.4 | element 5, asphere |
| 9 | 21.728 | 13.67 | air | asphere |
| 10 | 43.205 | 12 | 1.592014 / 67 | element 6, asphere |
| 11 | -44.134 | 12.35 | air | asphere |
| 12 | -18.057 | 1.2 | 1.69895 / 30.1 | element 7 |
| 13 | -39.016 | 11.78 | air |  |
| 14 | infinity | 2 | 1.516798 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.72026E-06 | -6.13511E-09 | 3.19538E-11 | -5.08717E-14 |
| 8 | 0 | -1.53071E-05 | 5.95902E-08 | -1.03151E-10 | -1.18635E-13 |
| 9 | 0 | -1.66843E-05 | 5.20407E-08 | 3.77076E-12 | -6.66338E-13 |
| 10 | 0 | 4.5895E-06 | -1.29121E-08 | 7.03681E-11 | -6.07907E-13 |
| 11 | 0 | -3.28037E-06 | -2.72677E-08 | 9.31069E-11 | -5.99753E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.61 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
