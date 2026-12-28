# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.87 to 6.1

- lens: US7952811B2/embodiment-2
- source: US7952811B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.87 to 6.1
- half_field_deg: 47.82 to 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.87 to 6.1, with a half
field of 47.82 to 12.58 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.87 | 47.82 | 15.979 | 3.036 | 2.459 |
| 2 | 7.99 | 4.14 | 26.02 | 6.072 | 8.561 | 2.465 |
| 3 | 17.47 | 6.1 | 12.58 | 1.6 | 20.597 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.914 | 1.05 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.496 | 1.68 | air | asphere |
| 3 | 7.158 | 1.65 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 11.811 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.486 | 1.9 | 1.61881 / 63.9 | element 3, asphere |
| 7 | -10.012 | 0.153 | air | asphere |
| 8 | 8.894 | 1.2 | 1.83481 / 42.7 | element 4 |
| 9 | 82.637 | 0.4 | 1.74077 / 27.8 | element 5 |
| 10 | 3.351 | d10 | air |  |
| 11 | 43.343 | 1.85 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -12.5 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.25759E-03 | -2.74004E-05 | 2.79017E-07 | -1.21596E-09 |
| 2 | 0 | -3.71139E-04 | 9.0887E-05 | -2.7269E-06 | 1.1647E-08 |
| 3 | 0 | -1.64768E-03 | 5.88422E-05 | -1.54023E-06 | 1.77084E-08 |
| 4 | 0 | -1.02198E-03 | 3.33332E-05 | -1.12716E-06 | 2.02348E-08 |
| 6 | -2.36381 | -5.30341E-04 | -1.85814E-04 | -2.90985E-06 | -3.43982E-06 |
| 7 | 4.23737 | -5.00643E-04 | -1.11059E-04 | -2.13554E-05 | -3.30322E-09 |
| 11 | 0 | 5.38581E-04 | -4.36449E-05 | 2.47117E-06 | -6.54183E-08 |
| 12 | 0 | 1.2188E-03 | -6.87382E-05 | 3.02394E-06 | -6.85585E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
