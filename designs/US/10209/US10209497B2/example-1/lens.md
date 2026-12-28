# Wide-angle lens, 9 elements, 2.35 mm, f/2.3

- lens: US10209497B2/example-1
- source: US10209497B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 2.3
- half_field_deg: 56.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 9 elements and 6 aspheric surfaces. The focal length is 2.35 mm at f/2.3, with a half field of
56.8 degrees.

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
- Half field: 56.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.98318 | 1.014 | 1.79999 / 30.26 | element 1 |
| 2 | 3.43522 | 0.901 | air |  |
| 3 | 22.50394 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.6822 | 2.676 | air | asphere |
| 5 | -12.22962 | 0.887 | 1.59282 / 68.62 | element 3 |
| 6 | 4.1539 | 0.199 | air |  |
| 7 | 4.87574 | 2.253 | 1.883 / 40.76 | element 4 |
| 8 | -10.36724 | 2.454 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 6.9263 | 1.255 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -3.01068 | 0.225 | air | asphere |
| 12 | -6.22711 | 0.563 | 1.804 / 35.5 | element 6 |
| 13 | 3.88656 | 1.837 | 1.497 / 81.54 | element 7 |
| 14 | -6.46816 | 0.225 | air |  |
| 15 | 12.75669 | 2.075 | 1.497 / 81.54 | element 8 |
| 16 | -3.74073 | 0.225 | air |  |
| 17 | -6.05338 | 0.563 | 1.6336 / 23.61 | element 9, asphere |
| 18 | -41.12208 | 3.024 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 5.9676977E-02 | -1.8990572E-02 | -3.2780212E-03 | 2.4889927E-03 | 1.4716371E-04 | -2.0522287E-04 |
| 4 | -5.1390485 | 2.9764722E-03 | 6.2876551E-02 | 7.0540585E-03 | -2.1279975E-02 | 3.3207437E-03 | 4.2352014E-03 | -1.5472241E-03 |
| 10 | 0 | 0 | -1.872141E-03 | -1.8046466E-02 | 1.4733917E-02 | 3.6186878E-03 | -1.1788037E-02 | 1.1521912E-03 |
| 11 | 0 | 4.510094E-17 | 6.0813774E-03 | -5.727676E-04 | -1.6174021E-02 | 1.6974606E-02 | 1.7954571E-03 | -1.2330821E-02 |
| 17 | 0 | 0 | 1.2353737E-02 | -2.8042453E-03 | -5.1293407E-03 | 1.1812411E-03 | 5.5506533E-04 | -3.4767942E-04 |
| 18 | 0 | 6.8531722E-19 | 1.8111073E-02 | -2.2225228E-03 | -4.5996703E-03 | 3.6467851E-04 | 4.0014983E-04 | -8.1268901E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -5.1083795E-06 | 1.1666699E-05 | -1.1875211E-06 |
| 4 | -1.6806023E-04 | 1.288398E-04 | -1.3417545E-05 |
| 10 | 2.0906485E-03 | 9.3063825E-04 | -8.6667852E-04 |
| 11 | 5.0358084E-03 | 7.5023543E-04 | -5.9413845E-04 |
| 17 | 2.9282318E-05 | 2.9839912E-05 | -7.311524E-06 |
| 18 | -1.6398236E-05 | -2.3621856E-06 | 6.8570032E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
