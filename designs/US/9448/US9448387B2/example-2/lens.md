# Miniature camera lens, 6 elements, 4.41 mm, f/2.2

- lens: US9448387B2/example-2
- source: US9448387B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.41 mm at f/2.2, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.777 | 0.614 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -4.101 | 0.109 | air | stop, asphere |
| 3 | -4.097 | 0.608 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.28 | 0.059 | air | asphere |
| 5 | -10.179 | 0.269 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.839 | 0.605 | air | asphere |
| 7 | -2.637 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -2.032 | 0.068 | air | asphere |
| 9 | 2.867 | 0.683 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.495 | 0.447 | air | asphere |
| 11 | -20.73 | 0.404 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.32 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.774E-02 | -5.967E-03 | -4.342E-02 | 2.143E-02 | 1.02E-02 | -2.197E-02 | 9.79E-03 |
| 2 | 0 | -2.032E-02 | 2.834E-03 | -2.865E-02 | 1.925E-02 | 2.745E-02 | -5.163E-02 | 2.546E-02 |
| 3 | 0 | 4.925E-02 | -1.824E-02 | 2.665E-02 | -5.057E-02 | 2.26E-02 | -5.001E-03 | 3.403E-03 |
| 4 | 0 | -2.168E-02 | -2.133E-02 | 2.034E-03 | 3.01E-04 | -6.787E-04 | 1.226E-03 | -6.058E-04 |
| 5 | 0 | -1.521E-01 | 4.348E-02 | 2.402E-02 | -4.407E-06 | 1.329E-02 | -1.46E-02 | 3.374E-03 |
| 6 | 0 | -8.509E-02 | 4.221E-02 | 2.434E-03 | 3.01E-03 | -6.542E-03 | 6.412E-03 | -1.976E-03 |
| 7 | 0 | 1.27E-01 | -1.213E-01 | 8.665E-02 | -5.967E-02 | 8.844E-03 | 5.705E-03 | -1.522E-03 |
| 8 | 0 | 2.921E-02 | 1.518E-02 | -1.487E-02 | 1.128E-03 | -1.116E-03 | 2.385E-04 | 2.474E-04 |
| 9 | 0 | -1.551E-01 | 5.179E-02 | -1.993E-02 | 2.061E-03 | -3.48E-04 | 1.802E-04 | -2.742E-06 |
| 10 | 0 | -1.238E-01 | 2.829E-02 | -8.372E-03 | 8.973E-04 | 2.093E-04 | -5.173E-05 | 2.629E-06 |
| 11 | 0 | -8.76E-02 | 1.537E-02 | 2.183E-04 | 2.367E-05 | -5.823E-05 | 6.483E-06 | -1.607E-07 |
| 12 | 0 | -9.78E-02 | 2.51E-02 | -3.643E-03 | 1.965E-04 | 8.839E-06 | -1.712E-06 | 6.852E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
