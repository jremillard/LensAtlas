# Miniature camera lens, 6 elements, 4.34 mm, f/2.4

- lens: US9939614B2/example-4
- source: US9939614B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2.4
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 4.34 mm at
f/2.4, with a half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.119 | 0.693 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.922 | 0.259 | air | stop, asphere |
| 3 | 6.115 | 0.526 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -4.838 | 0.049 | air | asphere |
| 5 | 29.808 | 0.444 | 1.6355 / 23.9 | element 3, asphere |
| 6 | 7.157 | 0.439 | air | asphere |
| 7 | -1.586 | 0.394 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.776 | 0.049 | air | asphere |
| 9 | 2.273 | 0.326 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 1.945 | 0.243 | air | asphere |
| 11 | 2.919 | 1.442 | 1.6142 / 26 | element 6, asphere |
| 12 | 2.744 | 0.25 | air | asphere |
| 13 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.403E-03 | -7.214E-03 | -6.015E-03 | 1.512E-02 | -2.152E-02 | 1.164E-02 | -2.353E-03 |
| 2 | 0 | 6.162E-03 | -3.128E-02 | -4.67E-03 | 7.362E-03 | -1.75E-02 | -5.933E-02 | 7.387E-02 |
| 3 | 0 | 3.074E-03 | 6.74E-02 | -3.162E-01 | 4.399E-01 | -2.449E-01 | -4.798E-02 | 5.457E-02 |
| 4 | 0 | -1.2E-03 | -1.288E-01 | 9.907E-02 | -7.458E-02 | 4.808E-02 | -1.676E-03 | -2.982E-02 |
| 5 | 0 | -5.3E-02 | -1.495E-01 | 1.371E-01 | -9.159E-02 | -3.756E-02 | 1.309E-01 | -8.324E-02 |
| 6 | 0 | -5.271E-02 | -1.06E-02 | -2.073E-02 | 2.016E-02 | -3.924E-03 | -5.276E-03 | 2.558E-03 |
| 7 | 0 | 5.926E-02 | -1.017E-02 | 1.028E-02 | 9.421E-03 | -6.57E-04 | -1.214E-04 | -2.892E-04 |
| 8 | 0 | -2.381E-02 | 8.25E-03 | 7.47E-03 | 4.799E-03 | 1.267E-03 | -1.239E-04 | -3.841E-04 |
| 9 | 0 | -6.579E-02 | -2.423E-02 | 9.859E-03 | -3.297E-04 | -7.23E-04 | -7.839E-05 | 3.833E-05 |
| 10 | 0 | -8.158E-02 | -1.08E-02 | 4.351E-03 | -1.257E-03 | -8.723E-05 | -3.896E-05 | 2.306E-06 |
| 11 | 0 | -1.138E-01 | 2.896E-02 | -5.443E-03 | -4.608E-04 | -3.871E-05 | 4.778E-05 | -5.522E-06 |
| 12 | 0 | -6.184E-02 | 8.621E-03 | -1.011E-03 | -7.968E-06 | 9.849E-06 | 1.871E-07 | -1.26E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
