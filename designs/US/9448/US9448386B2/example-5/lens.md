# Miniature camera lens, 7 elements, 8.23 mm, f/2

- lens: US9448386B2/example-5
- source: US9448386B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 2
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.23 mm at f/2, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.001 | 1.363 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 35.292 | 0.152 | air | stop, asphere |
| 3 | 13.633 | 0.509 | 1.6355 / 24 | element 2, asphere |
| 4 | 3.623 | 0.056 | air | asphere |
| 5 | 3.901 | 0.75 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 20.46 | 1.063 | air | asphere |
| 7 | -3.905 | 0.285 | 1.6355 / 24 | element 4, asphere |
| 8 | -4.397 | 0.083 | air | asphere |
| 9 | 21.531 | 1.014 | 1.6355 / 24 | element 5, asphere |
| 10 | 15.822 | 0.319 | air | asphere |
| 11 | 4.348 | 1.181 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.641 | 0.781 | air | asphere |
| 13 | 6.246 | 1.537 | 1.6355 / 24 | element 7, asphere |
| 14 | 3.481 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.574E-03 | 5.572E-05 | -1.146E-04 | 4.563E-06 | 4.723E-07 | -5.047E-08 | -1.997E-08 |
| 2 | 0 | 1.329E-02 | -1.471E-02 | 5.143E-03 | -9.126E-04 | 5.367E-05 | 6.015E-06 | -8.135E-07 |
| 3 | 0 | 1.603E-02 | -2.04E-02 | 7.418E-03 | -1.305E-03 | 9.477E-05 | 1.43E-06 | -4.258E-07 |
| 4 | 0 | 4.026E-03 | -1.28E-02 | 3.416E-03 | -3.539E-04 | 1.335E-06 | -3.641E-07 | 2.086E-07 |
| 5 | 0 | 1.803E-03 | -4.3E-03 | 1.32E-03 | -1.243E-04 | -1.962E-07 | 1.021E-06 | -3.326E-08 |
| 6 | 0 | -2.484E-03 | 1.224E-03 | 9.914E-04 | -3.372E-04 | 2.765E-05 | 5.27E-06 | -8.886E-07 |
| 7 | 0 | -1.188E-02 | 1.765E-03 | 1.543E-05 | -2.385E-05 | -1.347E-05 | 1.447E-06 | 2.9E-07 |
| 8 | 0 | -1.309E-02 | 2.037E-03 | -4.695E-05 | -5.699E-07 | -2.191E-06 | -2.017E-06 | 6.334E-07 |
| 9 | 0 | -5.313E-03 | -5.971E-04 | 5.06E-05 | -8.367E-06 | -2.573E-07 | 1.203E-07 | -1.622E-08 |
| 10 | 0 | -8.34E-03 | -1.896E-04 | 5.416E-05 | -4.072E-06 | 2.098E-07 | -2.675E-10 | -8.739E-10 |
| 11 | 0 | -1.125E-02 | -2.212E-05 | 2.165E-06 | 5.092E-07 | -5.409E-09 | 4.063E-10 | -9.054E-11 |
| 12 | 0 | -5.146E-03 | -3.399E-04 | 3.516E-05 | -1.702E-06 | 3.409E-08 | 1.156E-10 | -1.44E-11 |
| 13 | 0 | -2.129E-02 | 1.361E-03 | -3.313E-05 | -1.711E-08 | 5.519E-09 | 2.89E-11 | 3.019E-12 |
| 14 | -5.675 | -8.164E-03 | 4.582E-04 | -1.68E-05 | 2.931E-07 | 1.156E-08 | -6.697E-10 | 9.002E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
