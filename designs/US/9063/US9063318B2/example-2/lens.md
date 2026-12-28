# Miniature camera lens, 7 elements, 4.57 mm, f/1.61

- lens: US9063318B2/example-2
- source: US9063318B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 1.61
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 4.57 mm at f/1.61, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.953 | 0.411 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.225 | 0.346 | air | asphere |
| 3 | infinity | -0.31 | air | stop |
| 4 | 2.745 | 0.864 | 1.5346 / 56.16 | element 2, asphere |
| 5 | -4.089 | 0.025 | air | asphere |
| 6 | 2.662 | 0.29 | 1.6355 / 23.911 | element 3, asphere |
| 7 | 1.191 | 0.257 | air | asphere |
| 8 | 10.737 | 0.404 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -6.667 | 0.541 | air | asphere |
| 10 | -2.006 | 0.472 | 1.6355 / 23.911 | element 5, asphere |
| 11 | -2.227 | 0.025 | air | asphere |
| 12 | 2.562 | 0.393 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 5.661 | 0.5 | air | asphere |
| 14 | -4.423 | 0.301 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.284 | 0.06 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.588E-02 | -1.344E-02 | 3.083E-03 | -7.891E-03 | 3.747E-03 | -5.404E-04 | -7.675E-06 |
| 2 | 0 | -3.045E-02 | -1.724E-02 | -1.075E-03 | 3.276E-04 | 2.744E-04 | 7.486E-05 | -5.309E-05 |
| 4 | 0 | 1.627E-02 | -3.376E-03 | 6.697E-03 | -3.162E-04 | -3.939E-04 | 4.678E-05 | 3.204E-05 |
| 5 | 0 | 8.497E-02 | -3.529E-02 | 4.166E-03 | 5.606E-03 | -2.26E-03 | 2.208E-04 | -5.373E-06 |
| 6 | -23.99 | -7.432E-02 | 5.948E-03 | 8.369E-03 | -2.317E-04 | -5.54E-04 | -7.923E-06 | -9.315E-09 |
| 7 | -4.941 | 4.462E-03 | -2.683E-02 | 2.167E-02 | 3.019E-03 | -8.594E-03 | 4.813E-03 | -7.587E-09 |
| 8 | 0 | 1.333E-01 | -2.718E-02 | -2.275E-02 | 4.214E-03 | 7.364E-03 | -3.03E-03 | 0 |
| 9 | 0 | 1.166E-01 | 8.934E-03 | -2.356E-02 | 6.432E-03 | 8.451E-05 | -3.635E-04 | 0 |
| 10 | 0 | 1.762E-01 | -1.184E-01 | 4.596E-02 | -5.69E-03 | -1.236E-03 | 1.522E-04 | 5.674E-09 |
| 11 | -1.532 | 2.971E-02 | -2.115E-02 | -2.925E-04 | 3.66E-03 | -2.149E-04 | 2.478E-05 | -1.107E-04 |
| 12 | -14.19 | -1.16E-02 | -3.634E-02 | 7.211E-03 | 3.787E-04 | -5.306E-05 | -2.594E-05 | -5.533E-06 |
| 13 | 0 | 6.647E-03 | -4.47E-02 | 1.442E-02 | -2.277E-03 | 1.607E-04 | 1.246E-06 | 6.751E-07 |
| 14 | 2.05 | -4.529E-02 | 1.102E-02 | 7.039E-04 | -8.623E-05 | -2.641E-05 | 2.578E-07 | 4.09E-07 |
| 15 | -25.17 | -5.781E-02 | 1.019E-02 | -6.975E-04 | 1.016E-05 | -3.909E-06 | -1.033E-06 | 1.969E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
