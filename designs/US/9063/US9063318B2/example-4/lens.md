# Miniature camera lens, 7 elements, 4.67 mm, f/1.61

- lens: US9063318B2/example-4
- source: US9063318B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 1.61
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 4.67 mm at f/1.61, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.947 | 0.423 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.195 | 0.342 | air | asphere |
| 3 | infinity | -0.31 | air | stop |
| 4 | 2.907 | 0.852 | 1.5346 / 56.16 | element 2, asphere |
| 5 | -4.062 | 0.056 | air | asphere |
| 6 | 2.986 | 0.305 | 1.6355 / 23.911 | element 3, asphere |
| 7 | 1.21 | 0.22 | air | asphere |
| 8 | 10.737 | 0.389 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -6.667 | 0.535 | air | asphere |
| 10 | -2.463 | 0.478 | 1.6355 / 23.911 | element 5, asphere |
| 11 | -2.6 | 0.025 | air | asphere |
| 12 | 2.236 | 0.382 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.264 | 0.58 | air | asphere |
| 14 | -4.975 | 0.3 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.893 | 0.06 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.514E-02 | -1.267E-02 | 2.965E-03 | -7.975E-03 | 3.739E-03 | -5.366E-04 | -1.151E-05 |
| 2 | 0 | -2.981E-02 | -1.795E-02 | -1.062E-03 | 2.531E-04 | 1.878E-04 | 4.815E-05 | -3.502E-05 |
| 4 | 0 | 1.517E-02 | -1.896E-03 | 6.378E-03 | -3.606E-04 | -3.374E-04 | 1.398E-05 | 5.232E-05 |
| 5 | 0 | 8.718E-02 | -3.512E-02 | 4.702E-03 | 5.885E-03 | -1.9E-03 | 6.85E-05 | -1.702E-10 |
| 6 | -31.71 | -7.635E-02 | 5.147E-03 | 8.248E-03 | 1.08E-04 | -6.483E-04 | 7.455E-09 | 3.54E-09 |
| 7 | -5.117 | 5.084E-03 | -2.68E-02 | 1.936E-02 | 2.465E-03 | -8.552E-03 | 4.81E-03 | -7.751E-15 |
| 8 | 0 | 1.333E-01 | -2.718E-02 | -2.275E-02 | 4.214E-03 | 7.364E-03 | -3.03E-03 | 0 |
| 9 | 0 | 1.166E-01 | 8.934E-03 | -2.356E-02 | 6.432E-03 | 8.451E-05 | -3.635E-04 | 0 |
| 10 | 0 | 1.648E-01 | -1.034E-01 | 4.037E-02 | -6.22E-03 | -6.714E-04 | 2.031E-04 | -2.461E-08 |
| 11 | -1.779 | 3.002E-02 | -1.928E-02 | 1.61E-03 | 3.245E-03 | -6.733E-04 | 7.039E-06 | -2.005E-05 |
| 12 | -7.605 | -3.902E-03 | -2.818E-02 | 5.029E-03 | 4.479E-05 | -1.233E-05 | -2.613E-06 | 4.552E-07 |
| 13 | 0 | 1.529E-02 | -4.334E-02 | 1.402E-02 | -2.336E-03 | 1.72E-04 | 1.772E-06 | -1.893E-08 |
| 14 | 2.911 | -5.099E-02 | 1.168E-02 | 7.135E-04 | -6.781E-05 | -2.534E-05 | 2.218E-07 | 3.522E-07 |
| 15 | -42.08 | -4.642E-02 | 6.574E-03 | -5.918E-04 | 5.885E-05 | 3.887E-07 | -8.69E-07 | 1.116E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
