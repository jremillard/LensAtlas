# Miniature camera lens, 6 elements, 5.59 mm, f/3

- lens: US9341822B2/example-7
- source: US9341822B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: 3
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.59 mm at f/3, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.543 | 0.343 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.557 | 0.108 | air | stop, asphere |
| 3 | 2.573 | 0.693 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.368 | 0.046 | air | asphere |
| 5 | 24.576 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.17 | 0.674 | air | asphere |
| 7 | -1.708 | 0.423 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.798 | 0.348 | air | asphere |
| 9 | 2.535 | 0.509 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.44 | 0.544 | air | asphere |
| 11 | -2.749 | 0.405 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -6.157 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 1.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.425E-02 | -5.731E-03 | -6.587E-02 | 5.014E-02 | -1.499E-03 | -1.475E-02 | 4.102E-03 |
| 2 | 0 | -8.546E-02 | -9.353E-02 | -1.739E-02 | 2.901E-02 | 5.224E-02 | -5.801E-02 | 1.399E-02 |
| 3 | 0 | 3.398E-02 | -5.949E-02 | 3.317E-03 | 6.791E-03 | 1.762E-02 | -1.621E-02 | -2.591E-03 |
| 4 | 0 | 2.275E-02 | -4.423E-03 | 1.566E-03 | -2E-02 | 5.082E-03 | 5.211E-04 | -1.366E-04 |
| 5 | 0 | -1.541E-01 | 3.068E-02 | 2.597E-03 | 3.4E-03 | 1.51E-02 | -8.697E-03 | 3.304E-03 |
| 6 | 0 | -1.499E-01 | 3.668E-02 | -2.46E-03 | 3.961E-04 | -4.229E-03 | 7.933E-03 | -1.968E-03 |
| 7 | 0 | 1.518E-01 | -9.269E-02 | 6.624E-02 | -7.946E-02 | 5.477E-02 | -2.393E-02 | 3.482E-03 |
| 8 | 0 | 6.958E-02 | 2.231E-02 | -2.553E-03 | 3.319E-03 | -5.11E-03 | 1.803E-03 | 2.276E-05 |
| 9 | 0 | -1.701E-01 | 3.174E-02 | 2.149E-03 | -7.002E-03 | 1.417E-03 | 2.06E-04 | -6.997E-05 |
| 10 | 0 | -1.692E-01 | 4.425E-02 | -1.136E-02 | 1.114E-03 | 2.619E-04 | -6.733E-05 | 3.353E-06 |
| 11 | 0 | -1.72E-02 | 1.657E-02 | -3.265E-03 | 5.669E-04 | -7.87E-05 | 2.75E-06 | 3.348E-07 |
| 12 | 0 | -2.717E-02 | 2.082E-02 | -5.708E-03 | 5.634E-04 | 1.272E-05 | -5.969E-06 | 2.546E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
