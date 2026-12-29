# Miniature camera lens, 4 elements, 5.1 mm, f/4

- lens: US7965455B2/example-10
- source: US7965455B2
- example: Numerical Example 10, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 4
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 5.1 mm at f/4, with a
half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air |  |
| 2 | 2.58 | 0.732 | 1.553 / 71.7 | element 1, asphere |
| 3 | -14.655 | 0.336 | air | asphere |
| 4 | -344.136 | 0.5 | 1.632 / 23 | element 2, asphere |
| 5 | 6.157 | 0.7 | air | asphere |
| 6 | -2.573 | 1.068 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.281 | 0.1 | air | asphere |
| 8 | 5.433 | 0.85 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.351 | 0.85 | air | asphere |
| 10 | infinity | 0.145 | 1.518 / 64.1 |  |
| 11 | infinity | 0.939 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.15 | 6.062E-02 | -6.006E-02 | 2.032E-02 | -8.936E-03 | 0 | 0 | 0 |
| 3 | 9.485 | -4.818E-02 | -8.611E-03 | -3.694E-03 | -2.25E-03 | 0 | 0 | 0 |
| 4 | 0 | -2.163E-02 | -9.582E-04 | 1.788E-02 | -4.822E-03 | 0 | 0 | 0 |
| 5 | 1.361 | 1.382E-02 | -2.489E-03 | 7.942E-03 | 3.891E-05 | 0 | 0 | 0 |
| 6 | 1.397 | 3.563E-02 | -1.458E-02 | 1.167E-04 | -5.727E-04 | 0 | 0 | 0 |
| 7 | -4.117 | -6.274E-02 | 3.581E-02 | -1.595E-02 | 5.514E-03 | -1.917E-03 | 5.22E-04 | -5.727E-05 |
| 8 | 0 | -5.756E-02 | 1.463E-02 | -3.005E-03 | 3.635E-04 | -1.774E-05 | 0 | 0 |
| 9 | -6.45 | -3.08E-02 | 5.432E-03 | -8.12E-04 | 5.911E-05 | -1.871E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.012 | mm | 0.0321 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.469 | mm | 0.0758 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- **Doubtful value** `f_element2` (calculated -9.56557): printed f2=-9.469 vs -9.566 at the d-line
  indices; it matches an e-line index (about 1.639).
