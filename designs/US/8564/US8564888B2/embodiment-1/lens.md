# Miniature camera lens, 7 elements, 3.754 mm, f/3.2

- lens: US8564888B2/embodiment-1
- source: US8564888B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.754
- f_number: 3.2
- half_field_deg: 41.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal
length is 3.754 mm at f/3.2, with a half field of 41.41 degrees.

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
- Half field: 41.414 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7496 | 0.5421 | 1.9027 / 31 | element 1, asphere |
| 2 | 2.618 | 0.5723 | air | asphere |
| 3 | 3.56 | 0.7172 | 2.10223 / 16.77 | element 2, asphere |
| 4 | 5.642 | 3.941 | air | asphere |
| 5 | 2.1763 | 0.9187 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -44.5379 | 0.2 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.9838 | 0.6894 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -6.5431 | 0.5215 | 1.82114 / 24.06 | element 5 |
| 10 | 5.0933 | 1.025 | air | asphere |
| 11 | -4.9399 | 0.4461 | 1.77377 / 47.17 | element 6, asphere |
| 12 | 53.653 | 1.611 | air | asphere |
| 13 | -14.4249 | 0.8801 | 1.82114 / 24.06 | element 7, asphere |
| 14 | -5.067 | 0.2353 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -224.489 | 6.10008E-03 | -1.22957E-03 | 5.75218E-05 |
| 2 | 0.086 | -6.58139E-03 | 3.39688E-03 | -7.32903E-04 |
| 3 | -6.605 | -3.67877E-03 | 1.95938E-03 | -8.93682E-05 |
| 4 | -21.342 | -4.83678E-03 | 6.39538E-04 | 5.70942E-05 |
| 5 | -0.989 | 2.50732E-03 | 7.21049E-04 | 3.61962E-04 |
| 6 | -791.631 | -1.12792E-02 | 8.9354E-03 | -1.87646E-03 |
| 8 | 4.845 | -9.49342E-04 | 9.01956E-03 | -2.80204E-03 |
| 10 | -32.788 | 6.96684E-02 | -4.68501E-03 | 9.73012E-03 |
| 11 | -3.112 | 3.30281E-03 | -6.05974E-03 | -4.24602E-03 |
| 12 | -40363.004 | 2.29435E-02 | -1.24625E-02 | 9.19254E-04 |
| 13 | -1.394 | 4.97914E-03 | -1.14929E-03 | 9.38867E-05 |
| 14 | -2.722 | 1.16889E-02 | -2.73333E-03 | 1.79573E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.754 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.833 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.414 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.871264): spaces reproduce the printed total length 12.898,
  but the paraxial focus of the printed table is 0.871 in air, not the printed BF 0.833.
