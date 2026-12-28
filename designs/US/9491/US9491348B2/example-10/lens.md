# Camera lens, 9 elements, 53.32 mm, f/1.83

- lens: US9491348B2/example-10
- source: US9491348B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.32
- f_number: 1.83
- half_field_deg: 21.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 53.32 mm at f/1.83, with a half field of 21.99
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.894 | 2.07 | 1.592703 / 35.4 | element 1 |
| 2 | 46.919 | 9.46 | 1.72916 / 54.7 | element 2 |
| 3 | -55.11 | 0.3 | air |  |
| 4 | 30.404 | 1 | 1.69895 / 30.1 | element 3 |
| 5 | 17.548 | 7.84 | 1.7433 / 49.3 | element 4 |
| 6 | 138.012 | 1.7496 | air | asphere |
| 7 | -407.029 | 1 | 1.497103 / 81.6 | element 5 |
| 8 | 20.338 | 8.8007 | air | asphere |
| 9 | infinity | 6.5 | air | stop |
| 10 | 48.467 | 7 | 1.882023 / 37.2 | element 6, asphere |
| 11 | -37.904 | 0.1 | air | asphere |
| 12 | -56.509 | 2 | 1.51823 / 59 | element 7 |
| 13 | 34.503 | 8.16 | air |  |
| 14 | 259.503 | 7 | 1.603111 / 60.7 | element 8 |
| 15 | -16.547 | 1 | 1.75211 / 25 | element 9 |
| 16 | -176.821 | 17.42 | air |  |
| 17 | infinity | 2 | 1.516798 / 64.2 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.12187E-06 | -1.70635E-08 | 7.96207E-11 | -1.27256E-13 |
| 8 | 0 | -4.53262E-06 | 4.07566E-08 | -1.83308E-10 | 5.86949E-13 |
| 10 | 0 | 1.21333E-06 | 1.39809E-08 | -8.43583E-11 | 8.95908E-13 |
| 11 | 0 | 3.76413E-06 | 8.19974E-09 | -7.11489E-11 | 8.61844E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.32 | mm | 0.213 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
