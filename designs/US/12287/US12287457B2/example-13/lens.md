# Camera lens, 12 elements, 48.912 mm, f/1.03

- lens: US12287457B2/example-13
- source: US12287457B2
- example: Example 13, TABLE-US-00047 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.912
- f_number: 1.03
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 48.912 mm at f/1.03, with a half field of
16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.83201 | 2.4 | 1.56607 / 42.61 | element 1 |
| 2 | 86.55844 | 13.196 | air |  |
| 3 | -1112.59959 | 10 | 1.497 / 81.61 | element 2 |
| 4 | -74.96995 | 1.01 | air |  |
| 5 | 56.10284 | 7.35 | 1.92286 / 20.88 | element 3 |
| 6 | 168.76278 | 0.2 | air |  |
| 7 | 39.9994 | 10.364 | 1.497 / 81.61 | element 4 |
| 8 | 153.92109 | 0.2 | air |  |
| 9 | 33.63361 | 9.003 | 1.5835 / 61.79 | element 5 |
| 10 | 143.73093 | 1.5 | 1.89286 / 20.36 | element 6 |
| 11 | 32.94 | 2.35 | air |  |
| 12 | 58.54173 | 1.5 | 1.98613 / 16.48 | element 7 |
| 13 | 26.84925 | 7 | air |  |
| 14 | infinity | 11 | air | stop |
| 15 | -16.34007 | 2.374 | 1.68948 / 31.02 | element 8, asphere |
| 16 | -20.92321 | 0.2 | air | asphere |
| 17 | 46.16889 | 5.601 | 2.001 / 29.13 | element 9 |
| 18 | -34.75772 | 1.11 | 1.82933 / 23.53 | element 10 |
| 19 | 36.00359 | 1.259 | air |  |
| 20 | 65.48463 | 7.692 | 2.001 / 29.13 | element 11 |
| 21 | -21.60337 | 1.21 | 1.72399 / 28.8 | element 12 |
| 22 | -221.70851 | 15.398 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 15 | 0 | 1.164292E-05 | 2.1306014E-05 | -3.3814546E-06 | -1.9812243E-07 | 1.0663262E-07 | -1.5803952E-09 | -1.8092896E-09 |
| 16 | 0 | 1.4474213E-05 | 2.0258437E-05 | -4.040008E-06 | 4.7913832E-08 | 9.6017868E-08 | -8.4598138E-09 | -9.9449719E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 15 | 9.0694353E-11 | 1.818597E-11 | -1.4218748E-12 | -9.8519189E-14 | 1.1294372E-14 | 1.8703189E-16 | -4.5775183E-17 |
| 16 | 1.5710711E-10 | 4.0001956E-12 | -1.4517868E-12 | 1.3061204E-14 | 7.4850181E-15 | -2.013674E-16 | -2.0557864E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 15 | 5.1939904E-19 | 7.4994186E-20 | -2.1146255E-21 |
| 16 | 7.6973691E-19 | 2.3482464E-20 | -1.0301864E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.912 | mm | 0.196 | printed | TABLE-US-00047 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
