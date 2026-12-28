# Miniature camera lens, 5 elements, 3.85 mm, f/2.4

- lens: USRE46066E/example-4
- source: USRE46066E
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.4
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.85 mm at f/2.4, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.496 | 0.563 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | 11.052 | 0.054 | air | asphere |
| 3 | 4.359 | 0.318 | 1.6354 / 23.9 | element 2, asphere |
| 4 | 2.129 | 0.403 | air | asphere |
| 5 | 25.104 | 0.428 | 1.5346 / 56 | element 3, asphere |
| 6 | 100.397 | 0.488 | air | asphere |
| 7 | -5.675 | 0.357 | 1.5346 / 56 | element 4, asphere |
| 8 | -5.99 | 0.05 | air | asphere |
| 9 | 1.432 | 0.706 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.176 | 0.23 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.168E-03 | -4.526E-02 | 1.12E-01 | -1.002E-01 | 0 | 0 | 0 |
| 2 | 0 | -2.877E-01 | 7.705E-01 | -9.423E-01 | 3.788E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.725E-01 | 1.047E+00 | -1.321E+00 | 6.019E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.76E-01 | 5.612E-01 | -7.063E-01 | 3.859E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.054E-01 | 1.634E-01 | -1.966E-01 | 1.934E-01 | -4.027E-02 | -7.78E-02 | 7.807E-02 |
| 6 | 0 | -1.488E-01 | 8.112E-02 | -2.722E-01 | 5.006E-01 | -4.126E-01 | 1.597E-01 | -1.423E-02 |
| 7 | 0 | 3.653E-01 | -4.62E-01 | 3.053E-01 | -1.135E-01 | -4.476E-03 | 1.471E-02 | -2.496E-03 |
| 8 | 0 | 7.807E-02 | 3.337E-02 | -7.124E-02 | 3.117E-02 | -7.628E-03 | 1.616E-03 | -2.088E-04 |
| 9 | -1.19 | -4.506E-01 | 2.282E-01 | -5.418E-02 | 2.248E-03 | 1.456E-03 | -1.64E-04 | -1.308E-05 |
| 10 | -3.033 | -2.109E-01 | 1.145E-01 | -4.591E-02 | 1.134E-02 | -1.665E-03 | 1.403E-04 | -6.039E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
